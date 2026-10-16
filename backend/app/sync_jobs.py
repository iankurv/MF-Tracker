"""One entry point for independently runnable, locked, observable sync jobs."""
import argparse
import json
import os
from contextlib import contextmanager
from datetime import datetime, timedelta

from sqlalchemy import select, text, or_
from app.db import Session, engine
from app.models import Job, SyncState
from app.sync_policy import daily_slot
from app.active_equity import normalized

# Stable IDs shared by the scheduler and one-off containers. Never use hash().
JOBS = {
    'current': (582910, 'Daily NAV · AMFI'),
    'history': (582911, 'Per-fund gap repair · MFAPI'),
    'bootstrap_1m': (582912, 'One-month bootstrap · AMFI'),
    'bootstrap_5y': (582913, 'Five-year bulk history · AMFI'),
    'metrics': (582914, 'NAV-derived metrics'),
    'benchmarks_5y': (582915, 'Category reference benchmarks'),
    'portfolios': (582916, 'Monthly portfolio holdings'),
    'ter': (582917, 'Expense ratios · AMFI'),
    'active_equity_scores': (582918, 'Research scores · All supported families'),
    'amc_audits': (582919, 'Queued AMC maintenance'),
    'audit': (582920, 'Selected AMC audit'),
}
BOOTSTRAP_JOBS = ('bootstrap_1m', 'bootstrap_5y')
DAILY_RESEARCH_JOBS = ('benchmarks_5y', 'portfolios', 'ter', 'active_equity_scores', 'amc_audits')
AUTOMATIC_JOBS = ('current', 'history', *DAILY_RESEARCH_JOBS)


def job_mode(name):
    return 'setup' if name in BOOTSTRAP_JOBS else 'automatic' if name in AUTOMATIC_JOBS else 'manual'


RESEARCH_JOBS = {'benchmarks_5y', 'portfolios', 'ter', 'active_equity_scores', 'amc_audits', 'audit'}

@contextmanager
def job_lock(name):
    keys = ([582909] if name in RESEARCH_JOBS else []) + [JOBS[name][0]]
    with engine.connect() as connection:
        acquired = []
        try:
            for key in keys:
                if not connection.scalar(text('SELECT pg_try_advisory_lock(:key)'), {'key': key}):
                    yield False
                    return
                acquired.append(key)
            connection.commit()
            yield True
        finally:
            # Session advisory locks survive rollback and pooled connection return.
            for key in reversed(acquired):
                connection.execute(text('SELECT pg_advisory_unlock(:key)'), {'key': key})
            connection.commit()


def amc_audit_due(job, now=None):
    now = now or datetime.utcnow()
    attempted = (job.finished_at or job.last_success) if job.last_error else job.last_success
    return not attempted or attempted < now - timedelta(days=1 if job.last_error else 25)


def is_due(db, name, now=None):
    now = now or datetime.utcnow()
    job = db.get(Job, name)
    state = db.get(SyncState, name)
    if name in ('current', 'history') and state and state.next_request and state.next_request > now:
        return False
    if name == 'history':
        return True
    # Source errors retry without requiring a restart or another successful NAV import.
    retry_delay = timedelta(days=1) if name in ('portfolios', 'amc_audits') else timedelta(hours=1)
    if job and job.last_error and job.finished_at and job.finished_at > now - retry_delay:
        return False
    if name.startswith('bootstrap_'):
        current = db.get(Job, 'current')
        return bool(current and current.last_success and (not job or not job.last_success))
    if name == 'amc_audits':
        return any(amc_audit_due(j, now)
                   for j in db.scalars(select(Job).where(Job.name.like('amc_audit_requested:%'))))
    if not job or not job.last_success or job.last_error:
        return True
    if name == 'portfolios':
        return job.last_success < now - timedelta(days=25)
    if name == 'active_equity_scores':
        # Comparing to the start catches inputs completed while scoring was in flight.
        since = job.started_at or job.last_success
        upstream = ('current', 'history', 'bootstrap_1m', 'bootstrap_5y', 'metrics', 'benchmarks_5y', 'portfolios', 'ter', 'amc_audits', 'audit')
        if db.scalar(select(Job.name).where(or_(Job.name.in_(upstream),Job.name.like('ter:%'),Job.name.like('portfolios:%')), Job.last_success > since).limit(1)):
            return True
    return job.last_success < daily_slot(now)


def _execute(name, options):
    if name in ('current', 'history', 'bootstrap_1m', 'bootstrap_5y'):
        import httpx
        from app.nav_sync import run_job, bootstrap_recent_history, bootstrap_five_year_history
        if name == 'bootstrap_1m': return bootstrap_recent_history()
        if name == 'bootstrap_5y': return bootstrap_five_year_history()
        if options.get('client') is not None: return run_job(options['client'], name)
        with httpx.Client(timeout=90, follow_redirects=True) as client:
            return run_job(client, name)
    if name == 'benchmarks_5y':
        from app.benchmark_sync import sync_benchmarks
        return sync_benchmarks()
    if name == 'amc_audits':
        from app.amc_audit import retry_requested_audits
        return retry_requested_audits()
    if name == 'audit':
        from app.amc_audit import main
        return main(options.get('audit_args'))
    with Session() as db:
        if name == 'portfolios':
            from app.portfolio_sync import sync_portfolios
            return sync_portfolios(db, only_amc=options.get('amc'), months=options.get('months', 2), equity_only=not options.get('all_options', False))
        if name == 'ter':
            from app.score_sync import sync_ter
            return sync_ter(db, only_amc=options.get('amc'), all_options=options.get('all_options', False), refresh=options.get('refresh', False))
        if name == 'active_equity_scores':
            from app.score_sync import calculate_scores
            return calculate_scores(db, only_amc=options.get('amc'))
        if name == 'metrics':
            from app.ingestion import refresh_metrics
            from app.models import Fund
            funds = db.scalars(select(Fund).where(Fund.active.is_(True)).order_by(Fund.code)).all()
            for index, fund in enumerate(funds, 1):
                refresh_metrics(db, fund)
                if index % 250 == 0: db.commit()
            db.commit()
            return {'funds': len(funds)}
    raise ValueError('Unknown sync job: ' + name)


def run_sync_job(name, due_only=False, **options):
    if name not in JOBS: raise ValueError('Unknown sync job: ' + name)
    if name == 'ter' and due_only:
        # A daily refresh must see within-month changes, including IDCW plans.
        options.update(refresh=True, all_options=True)
    scheduled = due_only or name in ('current', 'history', 'bootstrap_1m', 'bootstrap_5y')
    if scheduled:
        with Session() as db:
            if not is_due(db, name): return {'job': name, 'status': 'not_due'}
    with job_lock(name) as acquired:
        if not acquired: return {'job': name, 'status': 'busy'}
        if scheduled:
            with Session() as db:
                if not is_due(db,name): return {'job':name,'status':'not_due'}
        # A targeted invocation must not postpone the next universe-wide refresh.
        record_name = name + ':' + normalized(options['amc']) if options.get('amc') else name
        with Session() as db:
            job = db.get(Job, record_name) or Job(name=record_name)
            job.started_at = datetime.utcnow(); job.finished_at = None; job.last_error = None
            db.add(job); db.commit()
        try:
            result = _execute(name, options)
            with Session() as db:
                job = db.get(Job, record_name)
                job.finished_at = datetime.utcnow()
                # Sources can retain partial checkpoints while reporting failures.
                error = job.last_error or (str(result['errors']) if isinstance(result, dict) and result.get('errors') else None)
                if error: job.last_error = error
                elif result is not None: job.last_success = job.finished_at
                db.commit()
            return {'job': name, 'status': 'partial' if error else 'completed' if result is not None else 'not_due', 'result': result}
        except Exception as exc:
            with Session() as db:
                job = db.get(Job, record_name); job.finished_at = datetime.utcnow(); job.last_error = str(exc)
                db.commit()
            raise


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('job', choices=[*JOBS, 'research', 'list'])
    parser.add_argument('--due', action='store_true', help='Respect persisted schedule/checkpoints')
    # Audit retains its existing scope/options and resumable report workflow.
    args, rest = parser.parse_known_args(argv)
    if args.job == 'list':
        print(json.dumps({key: label for key, (_, label) in JOBS.items()}, indent=2)); return
    if args.job == 'audit':
        result = run_sync_job('audit', audit_args=rest)
    else:
        options = argparse.ArgumentParser()
        options.add_argument('--amc', default=os.getenv('PORTFOLIO_AMC'))
        options.add_argument('--months', type=int, choices=range(1,25), default=int(os.getenv('PORTFOLIO_MONTHS', '2')))
        options.add_argument('--all-options', action='store_true', default=os.getenv('PORTFOLIO_EQUITY_ONLY', '1') == '0')
        options.add_argument('--refresh', action='store_true', help='Re-fetch current TER observations')
        values = vars(options.parse_args(rest))
        if values['amc'] and args.job not in ('portfolios','ter','active_equity_scores','research'):
            options.error('--amc is supported for portfolios, ter, active_equity_scores and research; use audit for AMC maintenance')
        names = ['ter', 'active_equity_scores'] if args.job == 'research' else [args.job]
        result = [run_sync_job(name, due_only=args.due, **values) for name in names]
    print(json.dumps(result, default=str, indent=2), flush=True)
    rows = result if isinstance(result, list) else [result]
    if any(row['status'] in ('partial', 'busy') for row in rows): raise SystemExit(1)

if __name__ == '__main__': main()
