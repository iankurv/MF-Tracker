import json, time
from datetime import datetime, timedelta
import httpx
from sqlalchemy import select, or_, text
from app.db import Session, engine
from app.models import Fund, Nav, Job
from app.ingestion import import_current, archive, refresh_metrics
from sqlalchemy.dialects.postgresql import insert
from math import isfinite
def main():
    with engine.connect() as lock:
        if not lock.scalar(text("SELECT pg_try_advisory_lock(582904)")):
            raise RuntimeError("Another worker is already running")
        with httpx.Client(timeout=90,follow_redirects=True) as client:
            while True:
                with Session() as db:
                    now=datetime.utcnow()
                    job=db.get(Job,"current") or Job(name="current")
                    db.add(job)
                    try:
                        if not job.last_success or now-job.last_success>timedelta(hours=6):
                            response=client.get("https://portal.amfiindia.com/spages/NAVAll.txt")
                            response.raise_for_status()
                            count=import_current(db,response.text)
                            for fund in db.scalars(select(Fund).where(Fund.history_checked.is_not(None))):
                                refresh_metrics(db,fund)
                            job.last_success=now; job.last_error=None
                            db.commit()
                            print(f"Current NAV refresh: {count} rows",flush=True)
                        fund=db.scalar(select(Fund).where(Fund.history_checked.is_(None),or_(Fund.retry_after.is_(None),Fund.retry_after<=now)).order_by(Fund.code).limit(1))
                        if fund:
                            response=client.get(f"https://api.mfapi.in/mf/{fund.code}")
                            if response.status_code==429:
                                try: delay=max(60,min(86400,int(response.headers.get("Retry-After","900"))))
                                except ValueError: delay=900
                                print(f"Provider rate limit; sleeping {delay}s",flush=True)
                                time.sleep(delay)
                                continue
                            response.raise_for_status()
                            payload=response.json()
                            rows=payload.get("data",[])
                            if not rows: raise ValueError("Empty historical response")
                            raw=archive(db,"MFAPI",response.text,[])
                            seen=set()
                            for row in rows:
                                day=datetime.strptime(row["date"],"%d-%m-%Y").date()
                                value=float(row["nav"])
                                if not isfinite(value) or value<=0 or day>now.date() or day in seen: raise ValueError("Invalid historical NAV")
                                seen.add(day)
                                stmt=insert(Nav).values(code=fund.code,day=day,value=value,raw_id=raw.id)
                                db.execute(stmt.on_conflict_do_nothing(index_elements=["code","day"]))
                            db.flush()
                            refresh_metrics(db,fund)
                            fund.history_checked=now
                            db.commit()
                            print(f"History complete: {fund.code}, {len(rows)} rows",flush=True)
                    except Exception as exc:
                        db.rollback()
                        job=db.get(Job,"current") or Job(name="current")
                        job.last_error=str(exc); db.add(job)
                        if "fund" in locals() and fund:
                            fund.retry_after=now+timedelta(hours=12)
                        db.commit()
                        print(f"Retry later: {exc}",flush=True)
                        time.sleep(60)
                # One request per 15 seconds at most, checkpointed per scheme.
                time.sleep(15)
if __name__=="__main__":
    main()
