import hashlib, math
from datetime import datetime, date
from sqlalchemy import select, update
from sqlalchemy.dialects.postgresql import insert
from app.models import Fund, Nav, Raw, ExcludedFund
from app.analytics import calculate
def parse_amfi(text):
    records, errors = [], []
    header, amc, category = None, None, None
    for line in text.splitlines():
        fields = [x.strip() for x in line.split(";")]
        if fields[0].lstrip("\ufeff") == "Scheme Code":
            header = {x.lower():i for i,x in enumerate(fields)}
            continue
        if len(fields)==1:
            if "schemes" in line.lower(): category=line.strip()
            elif "mutual fund" in line.lower(): amc=line.strip()
            continue
        if not fields[0].isdigit(): continue
        try:
            if not header: raise ValueError("Missing header")
            published=fields[header["net asset value"]].strip().upper()
            value=None if published in ("","N.A.","NA") else float(published)
            day=datetime.strptime(fields[header["date"]], "%d-%b-%Y").date()
            if (value is not None and (not math.isfinite(value) or value<0)) or day>date.today(): raise ValueError("Invalid NAV/date")
            name=fields[header.get("scheme name",header.get("nav name"))]
            plan=fields[header["plan"]] if "plan" in header else ("Direct" if "direct" in name.lower() else "Regular" if "regular" in name.lower() else "")
            option=fields[header["option"]] if "option" in header else ("Growth" if "growth" in name.lower() else "IDCW" if "idcw" in name.lower() else "")
            segment=next((s for s in ("Equity","Debt","Hybrid") if s.lower() in (category or "").lower()), "Others")
            records.append(dict(code=fields[0],name=name,plan=plan,option=option,category=category,amc=amc,segment=segment,day=day,value=value or None))
        except (ValueError, KeyError, IndexError) as exc: errors.append(str(exc))
    if not records: errors.append("No valid NAV records")
    return records, errors
def archive(db, source, text, errors):
    digest=hashlib.sha256(text.encode()).hexdigest()
    raw=db.scalar(select(Raw).where(Raw.digest==digest))
    if not raw:
        raw=Raw(source=source,digest=digest,payload=text,status="PARTIAL" if errors else "VALID",errors=errors[:100])
        db.add(raw); db.flush()
    else:
        raw.status="PARTIAL" if errors else "VALID";raw.errors=errors[:100]
    return raw
def import_amfi(db, text, source="AMFI", require_clean=False, existing_only=False, mark_active=False):
    records, errors=parse_amfi(text)
    raw=archive(db,source,text,errors)
    if not records:
        db.commit()
        raise ValueError("AMFI response contains no valid NAV records")
    if require_clean and errors:
        raw.status="REJECTED";db.commit()
        raise ValueError(f"AMFI history rejected: {errors[0]}")
    if existing_only:
        allowed=set(db.scalars(select(Fund.code).where(Fund.active.is_(True))))
        records=[r for r in records if r["code"] in allowed]
    funds={r["code"]:{k:v for k,v in r.items() if k not in ("day","value")} for r in records}
    if mark_active:
        excluded=set(db.scalars(select(ExcludedFund.code)))
        records=[r for r in records if r["code"] not in excluded]
        for fund in funds.values(): fund["active"]=True
        funds={code:fund for code,fund in funds.items() if code not in excluded}
    if not existing_only:
        for offset in range(0,len(funds),500):
            batch=list(funds.values())[offset:offset+500]
            stmt=insert(Fund).values(batch)
            fields=["name","plan","option","category","amc","segment"]+(["active"] if mark_active else [])
            changes={k:getattr(stmt.excluded,k) for k in fields}
            db.execute(stmt.on_conflict_do_update(index_elements=["code"],set_=changes))
    nav=[dict(code=r["code"],day=r["day"],value=r["value"],raw_id=raw.id) for r in records if r["value"] is not None]
    for offset in range(0,len(nav),500):
        stmt=insert(Nav).values(nav[offset:offset+500])
        db.execute(stmt.on_conflict_do_update(index_elements=["code","day"],set_={"value":stmt.excluded.value,"raw_id":stmt.excluded.raw_id}))
    db.commit()
    return len(records)

def import_current(db, text):
    db.execute(update(Fund).values(active=False))
    return import_amfi(db,text,mark_active=True)
def refresh_metrics(db, fund):
    rows=db.execute(select(Nav.day, Nav.value).where(Nav.code==fund.code).order_by(Nav.day)).all()
    fund.metrics=calculate(rows) if "growth" in (fund.option or "").lower() else {"score_status":"Distribution-adjusted history required for this option"}
