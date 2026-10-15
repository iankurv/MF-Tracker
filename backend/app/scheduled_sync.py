"""Run independent NAV, bootstrap, research and heartbeat loops in one worker."""
import signal
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from threading import Event
import httpx
from sqlalchemy import select, text
from app.db import Session, engine
from app.models import Job
from app.sync_jobs import run_sync_job, BOOTSTRAP_JOBS, DAILY_RESEARCH_JOBS

stopping = Event()
research_due = Event()
bootstrap_attempted = Event()


def heartbeat():
    with Session() as db:
        job = db.get(Job, 'worker') or Job(name='worker')
        job.last_success = datetime.utcnow(); job.last_error = None
        db.add(job); db.commit()


def heartbeat_loop():
    while not stopping.is_set():
        try: heartbeat()
        except Exception as exc: print(f'Worker heartbeat: {exc}', flush=True)
        stopping.wait(30)


def source_loop(source):
    with httpx.Client(timeout=90, follow_redirects=True) as client:
        while not stopping.is_set():
            if source == 'history' and not bootstrap_attempted.is_set():
                stopping.wait(10); continue
            try:
                result = run_sync_job(source, due_only=True, client=client)
                if source == 'current' and result['status'] == 'completed': research_due.set()
            except Exception as exc:
                print(f'{source}: {exc}; persisted checkpoint retained', flush=True)
            stopping.wait(10)


def bootstrap_loop():
    while not stopping.is_set():
        try:
            with Session() as db:
                completed = set(db.scalars(select(Job.name).where(Job.name.in_(BOOTSTRAP_JOBS), Job.last_success.is_not(None))))
        except Exception as exc:
            print(f'Bootstrap checkpoint read: {exc}; retry scheduled', flush=True)
            stopping.wait(30)
            continue
        pending = [name for name in BOOTSTRAP_JOBS if name not in completed]
        if not pending:
            bootstrap_attempted.set()
            return
        finished = True
        for name in pending:
            if stopping.is_set(): return
            try:
                result = run_sync_job(name, due_only=True)
                if result['status'] == 'completed': research_due.set()
                else: finished = False
            except Exception as exc:
                finished = False
                print(f'{name}: {exc}; retry from checkpoint', flush=True)
        bootstrap_attempted.set()
        if finished: continue
        stopping.wait(3600)


def run_daily_research():
    # Expensive queued audits come last so they cannot postpone daily calculations.
    for name in DAILY_RESEARCH_JOBS:
        if stopping.is_set(): return
        try:
            result = run_sync_job(name, due_only=True)
            if result['status'] not in ('not_due', 'busy'): print(result, flush=True)
        except Exception as exc: print(f'{name}: {exc}; automatic retry scheduled', flush=True)


def research_loop():
    while not stopping.is_set():
        research_due.wait(300); research_due.clear()
        if not stopping.is_set(): run_daily_research()


def main():
    stopping.clear(); research_due.set(); bootstrap_attempted.clear()
    def stop(*_):
        stopping.set(); research_due.set()
    signal.signal(signal.SIGTERM, stop); signal.signal(signal.SIGINT, stop)
    with engine.connect() as lock:
        if not lock.scalar(text('SELECT pg_try_advisory_lock(582904)')):
            raise RuntimeError('Another scheduler is running; one-off sync jobs remain available')
        lock.commit()
        try:
            with ThreadPoolExecutor(max_workers=5) as pool:
                tasks = [pool.submit(heartbeat_loop), pool.submit(source_loop, 'current'),
                         pool.submit(source_loop, 'history'), pool.submit(bootstrap_loop), pool.submit(research_loop)]
                for task in tasks: task.result()
        finally:
            lock.execute(text('SELECT pg_advisory_unlock(582904)')); lock.commit()

if __name__ == '__main__': main()
