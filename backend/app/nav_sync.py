"""NAV sync implementations; scheduling and locking live in sync_jobs/scheduled_sync."""
import time, random
from zoneinfo import ZoneInfo
from datetime import datetime, timedelta
import httpx
from sqlalchemy import select, or_
from sqlalchemy.dialects.postgresql import insert
from app.db import Session
from app.models import Fund, Nav, Job, SyncState
from app.ingestion import import_current, import_amfi, archive, refresh_metrics
from app.sync_policy import daily_slot, retry_seconds, history_cutoff, bootstrap_cutoff, bulk_history_windows
from app.history_validation import validate_history, HistoryDataError

def run_job(client, source):
    now=datetime.utcnow()
    with Session() as db:
        state=db.scalar(select(SyncState).where(SyncState.name==source).with_for_update())
        if not state:
            state=SyncState(name=source,failures=0);db.add(state);db.commit()
        if state.next_request and state.next_request>now: return
        job=db.get(Job,source)
        if not job:
            job=Job(name=source);db.add(job);db.commit()
        code=None
        params=None
        today=datetime.now(ZoneInfo("Asia/Kolkata")).date()
        cutoff=history_cutoff(today)
        if source=="current":
            if job.last_success and job.last_success>=daily_slot(now): return
            url="https://portal.amfiindia.com/spages/NAVAll.txt"
        else:
            fund=db.scalar(select(Fund).where(Fund.active.is_(True),or_(Fund.history_checked.is_(None),Fund.history_checked<now-timedelta(days=30)),or_(Fund.retry_after.is_(None),Fund.retry_after<=now)).order_by(Fund.history_checked.asc().nullsfirst(),Fund.code).limit(1))
            if not fund:
                job.last_error=None;state.failures=0;state.next_request=now+timedelta(minutes=5);db.commit();return
            code=fund.code
            url=f"https://api.mfapi.in/mf/{code}"
            params={"startDate":cutoff.isoformat(),"endDate":today.isoformat()}
        state.next_request=now+timedelta(seconds=60+random.uniform(0,10))
        db.commit()
        response=None
        try:
            response=client.get(url,params=params);response.raise_for_status()
            if source=="current":
                count=import_current(db,response.text)
                for fund in db.scalars(select(Fund).where(Fund.active.is_(True))): refresh_metrics(db,fund)
            else:
                try:
                    payload=response.json()
                except ValueError as exc:
                    raise HistoryDataError('Malformed historical JSON') from exc
                validated=validate_history(payload,cutoff,today)
                raw=archive(db,"MFAPI",response.text,[])
                # Reduce database round trips without increasing provider requests.
                for offset in range(0,len(validated),500):
                    batch=[dict(code=code,day=day,value=value,raw_id=raw.id) for day,value in validated[offset:offset+500]]
                    stmt=insert(Nav).values(batch)
                    db.execute(stmt.on_conflict_do_nothing(index_elements=["code","day"]))
                db.flush();fund=db.get(Fund,code);refresh_metrics(db,fund)
                fund.history_checked=now;fund.retry_after=None;count=len(validated)
            job.last_success=datetime.utcnow();job.last_error=None;state.failures=0
            db.commit();print(f"{source}: {code or 'universe'}: {count} NAVs synced",flush=True)
            return True
        except HistoryDataError as exc:
            db.rollback()
            state=db.get(SyncState,source)
            # Retain ordinary request spacing, but isolate data failures to this fund.
            state.failures=0
            fund=db.get(Fund,code);fund.retry_after=datetime.utcnow()+timedelta(hours=24)
            raw=archive(db,'MFAPI',response.text,[str(exc)])
            raw.status='REJECTED';raw.errors=[str(exc)]
            job=db.get(Job,source);job.last_error=f'Fund {code} deferred: {exc}'
            db.commit()
            print(f'Fund {code} deferred for 24h: {exc}; other funds continue',flush=True)
        except Exception as exc:
            db.rollback();state=db.get(SyncState,source)
            header=response.headers.get("Retry-After") if response is not None else None
            provider_pause=response is not None and (response.status_code in (429,403) or (response.status_code>=400 and bool(header)))
            if code and not provider_pause:
                # A timeout, 404, server error or local failure belongs to this fund.
                # The reserved request interval remains in force for the next fund.
                state.failures=0
                db.get(Fund,code).retry_after=datetime.utcnow()+timedelta(hours=1)
                job=db.get(Job,source);job.last_error=f'Fund {code} deferred: {exc}'
                db.commit()
                print(f'Fund {code} fetch failed; retry in 1h; moving to next fund: {exc}',flush=True)
                return
            state.failures+=1
            delay=retry_seconds(header,state.failures,datetime.utcnow())
            state.next_request=datetime.utcnow()+timedelta(seconds=delay+random.uniform(0,30))
            job=db.get(Job,source);job.last_error=str(exc)
            if code: db.get(Fund,code).retry_after=state.next_request
            db.commit();print(f"{source}: {exc}; next request after {state.next_request} UTC",flush=True)
def bootstrap_recent_history():
    with Session() as db:
        job=db.get(Job,"bootstrap_1m")
        if job and job.last_success: return
    today=datetime.now(ZoneInfo("Asia/Kolkata")).date()
    start=bootstrap_cutoff(today)
    url="https://portal.amfiindia.com/DownloadNAVHistoryReport_Po.aspx"
    params={"frmdt":start.strftime("%d-%b-%Y"),"todt":today.strftime("%d-%b-%Y")}
    with httpx.Client(timeout=180,follow_redirects=True) as client, Session() as db:
        job=db.get(Job,"bootstrap_1m") or Job(name="bootstrap_1m")
        db.add(job)
        try:
            response=client.get(url,params=params);response.raise_for_status()
            count=import_amfi(db,response.text,f"AMFI-HISTORY:{start}:{today}",require_clean=True,existing_only=True)
            for fund in db.scalars(select(Fund).where(Fund.active.is_(True))): refresh_metrics(db,fund)
            job=db.get(Job,"bootstrap_1m");job.last_success=datetime.utcnow();job.last_error=None
            db.commit();print(f"bootstrap_1m: {count} NAVs synced",flush=True)
            return {'navs':count}
        except Exception as exc:
            db.rollback();job=db.get(Job,"bootstrap_1m") or Job(name="bootstrap_1m")
            job.last_error=str(exc);db.add(job);db.commit()
            print(f"bootstrap_1m: {exc}; automatic retry scheduled",flush=True)
            raise

def bootstrap_five_year_history():
    name="bootstrap_5y"
    today=datetime.now(ZoneInfo("Asia/Kolkata")).date()
    with Session() as db:
        job=db.get(Job,name)
        if job and job.last_success: return
        state=db.get(SyncState,name)
        if not state:
            state=SyncState(name=name,failures=0);db.add(state);db.commit()
        start=state.next_request.date() if state.next_request else None
    url="https://portal.amfiindia.com/DownloadNAVHistoryReport_Po.aspx"
    try:
        with httpx.Client(timeout=300,follow_redirects=True) as client:
            for start,end in bulk_history_windows(today,start):
                params={"frmdt":start.strftime("%d-%b-%Y"),"todt":end.strftime("%d-%b-%Y")}
                response=client.get(url,params=params);response.raise_for_status()
                with Session() as db:
                    count=import_amfi(db,response.text,f"AMFI-HISTORY:{start}:{end}",require_clean=True,existing_only=True)
                    state=db.get(SyncState,name);state.next_request=datetime.combine(end+timedelta(days=1),datetime.min.time())
                    state.failures=0;db.commit()
                print(f"{name}: {start} to {end}: {count} NAVs synced",flush=True)
                time.sleep(2)
        now=datetime.utcnow()
        with Session() as db:
            codes=db.scalars(select(Fund.code).where(Fund.active.is_(True)).order_by(Fund.code)).all()
            for index,code in enumerate(codes,1):
                fund=db.get(Fund,code)
                refresh_metrics(db,fund);fund.history_checked=now;fund.retry_after=None
                if index%250==0: db.commit()
            job=db.get(Job,name) or Job(name=name);job.last_success=now;job.last_error=None
            state=db.get(SyncState,name);state.next_request=None;state.failures=0
            db.add(job);db.commit()
        print(f"{name}: five-year bulk history and metrics complete",flush=True)
        return {'funds':len(codes)}
    except Exception as exc:
        with Session() as db:
            job=db.get(Job,name) or Job(name=name);job.last_error=str(exc);db.add(job)
            state=db.get(SyncState,name) or SyncState(name=name,failures=0)
            state.failures+=1;db.add(state);db.commit()
        print(f"{name}: {exc}; checkpoint retained for automatic retry",flush=True)
        raise
