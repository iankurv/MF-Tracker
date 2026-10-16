"""Audit explicitly selected houses sequentially, retaining each completed checkpoint."""
import argparse, json, os, time
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path
import httpx
from sqlalchemy import select, func, or_
from sqlalchemy.dialects.postgresql import insert
from app.db import Session
from app.models import Fund, Nav, Disclosure, Score, Job, SyncState, Raw
from app.active_equity import normalized, is_growth
from app.ingestion import archive, category_segment, refresh_metrics
from app.portfolio_engine import portfolio_issues
from app.portfolio_sync import sync_portfolios
from app.score_sync import VERSION, eligible_fund, sync_ter, calculate_scores
from app.benchmark_api import mapped_benchmark
from app.history_validation import validate_history, HistoryDataError
from app.sync_policy import history_cutoff, retry_seconds


def audit(db, amc):
    funds=[f for f in db.scalars(select(Fund).order_by(Fund.code)) if normalized(f.amc)==normalized(amc)]
    if not funds: raise ValueError('No funds match this fund house')
    rows=[]
    for f in funds:
        nav=db.execute(select(func.count(Nav.day),func.min(Nav.day),func.max(Nav.day)).where(Nav.code==f.code)).one()
        disclosures=list(db.scalars(select(Disclosure).where(Disclosure.code==f.code).order_by(Disclosure.day,Disclosure.id)))
        portfolios=[d for d in disclosures if d.kind=='portfolio'];ters=[d for d in disclosures if d.kind=='ter']
        p=portfolios[-1] if portfolios else None;t=ters[-1] if ters else None
        factsheets=[d for d in disclosures if d.kind=='factsheet']
        factsheet=factsheets[-1] if factsheets else None
        score=db.scalar(select(Score).where(Score.code==f.code,Score.version==VERSION).order_by(Score.as_of.desc()))
        benchmark=mapped_benchmark(db,f.code)
        gaps=[]
        if not nav[0]: gaps.append('NAV history missing')
        elif nav[2]<date.today()-timedelta(days=14): gaps.append('Source NAV is stale; verify whether option still publishes NAV')
        if not p: gaps.append('Portfolio not loaded')
        elif portfolio_issues(p.data or {}): gaps.extend(portfolio_issues(p.data or {}))
        if p and p.day<date.today()-timedelta(days=60): gaps.append('Portfolio older than 60 days')
        if not t: gaps.append('TER not loaded')
        elif t.day<date.today()-timedelta(days=75): gaps.append('TER older than 75 days')
        if not factsheet: gaps.append('Official factsheet metadata not loaded')
        elif factsheet.day<date.today()-timedelta(days=75): gaps.append('Published factsheet metadata older than 75 days')
        if not benchmark or not benchmark.get('nav'): gaps.append('Category-reference benchmark unavailable')
        gaps.append('Official scheme benchmark return series not verified')
        if not is_growth(f.option): gaps.append('IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns')
        score_inputs=(score.components or {}).get('inputs',{}) if score else {}
        reasons=[]
        if not eligible_fund(f): reasons.append('Current score model does not support this plan/option/category')
        if eligible_fund(f) and (score_inputs.get('monthly_observations') or 0)<36: reasons.append('Fewer than 36 aligned monthly returns')
        if score and (score.components or {}).get('peer_count',0)<10: reasons.append('Fewer than 10 comparable peers')
        if score:
            missing=(score.components or {}).get('missing',[])
            reasons.extend('Score component not available: '+m for m in missing)
        rows.append({'code':f.code,'name':f.name,'active':f.active,'category':f.category,'segment':f.segment,'plan':f.plan,'option':f.option,'nav_count':nav[0],'nav_start':str(nav[1]) if nav[1] else None,'nav_end':str(nav[2]) if nav[2] else None,'portfolio_months':len({d.day.strftime('%Y-%m') for d in portfolios}),'portfolio_date':str(p.day) if p else None,'portfolio_total':sum(h['weight'] for h in p.data.get('holdings',[])) if p else None,'portfolio_source':p.source if p else None,'ter_date':str(t.day) if t else None,'ter':t.data.get('ter') if t else None,'reference':benchmark.get('name') if benchmark else None,'reference_verified':False,'score':score.value if score else None,'score_coverage':score.coverage if score else None,'score_reasons':reasons,'gaps':gaps})
        rows[-1]['factsheet']=factsheet.data if factsheet else None
        rows[-1]['source_checks']={'official_benchmark':(factsheet.data or {}).get('official_benchmark') if factsheet else None,'aum_present':bool(factsheet and (factsheet.data or {}).get('aum_inr')),'duration_present':bool(factsheet and (factsheet.data or {}).get('modified_duration')),'holdings_with_rating':sum(bool(h.get('rating')) for h in (p.data or {}).get('holdings',[])) if p else 0,'ter_observations':len({d.day for d in ters}),'portfolio_dates':sorted({str(d.day) for d in portfolios})}
        invalid_dates=[str(d.day) for d in portfolios if portfolio_issues(d.data or {})]
        rows[-1]['source_checks']['invalid_portfolio_dates']=invalid_dates
        if invalid_dates: gaps.append('Invalid historical portfolios excluded: '+', '.join(invalid_dates))
    active=[r for r in rows if r['active']]
    summary={'records':len(rows),'active':len(active),'inactive':len(rows)-len(active),'segments':dict(Counter(r['segment'] for r in active)),'nav_present':sum(bool(r['nav_count']) for r in active),'nav_recent':sum(bool(r['nav_end']) and r['nav_end']>=str(date.today()-timedelta(days=14)) for r in active),'portfolio_present':sum(bool(r['portfolio_date']) for r in active),'portfolio_valid':sum(r['portfolio_total'] is not None and .95<=r['portfolio_total']<=1.05 for r in active),'factsheet_present':sum(r['factsheet'] is not None for r in active),'ter_present':sum(r['ter'] is not None for r in active),'scored':sum(r['score'] is not None for r in active),'gap_counts':dict(Counter(g for r in active for g in r['gaps']))}
    return {'amc':amc,'as_of':datetime.utcnow().isoformat()+'Z','summary':summary,'funds':rows,'limitations':['Category references remain provisional; official scheme benchmark verification is not inferred from data presence.','Debt credit quality, duration and liquidity; passive AUM/liquidity; hybrid allocation stability still have unimplemented score components.','Short inception histories and small peer groups cannot be fixed by fabricating observations.','IDCW requires distributions for total-return scoring.','Holdings HHI is per security; consolidated issuer groups still require issuer identity data.']}


def repair_history(client, code):
    from app.sync_jobs import job_lock
    with job_lock('history') as acquired:
        if not acquired: raise ValueError('Historical sync is already using the provider; targeted repair deferred')
        return _repair_history(client,code)


def _repair_history(client, code):
    # Share the existing provider cooldown; the background history loop sees the reservation.
    wait_started=time.monotonic()
    while True:
        with Session() as db:
            state=db.scalar(select(SyncState).where(SyncState.name=='history').with_for_update())
            now=datetime.utcnow()
            pause=max(0,(state.next_request-now).total_seconds()) if state and state.next_request else 0
            pending=db.scalar(select(Fund.code).where(Fund.active.is_(True),or_(Fund.history_checked.is_(None),Fund.history_checked<now-timedelta(days=30)),or_(Fund.retry_after.is_(None),Fund.retry_after<=now)).limit(1))
            history_job=db.get(Job,'history')
            if pause>70 and state and not state.failures and not pending and history_job and history_job.last_success and history_job.last_success<now-timedelta(seconds=70):
                pause=0  # The scheduler's five-minute idle wakeup is not a provider cooldown.
            if pause>300: raise ValueError('Existing NAV provider cooldown exceeds five minutes; targeted repair deferred')
            if time.monotonic()-wait_started>180: raise ValueError('NAV provider slot unavailable; repair deferred so disclosures can proceed')
            if pause<=0:
                if not state: state=SyncState(name='history',failures=0);db.add(state)
                state.next_request=now+timedelta(seconds=70);db.commit();break
        time.sleep(min(pause,30))
    response=client.get(f'https://api.mfapi.in/mf/{code}')
    if response.status_code in (403,429) or (response.status_code>=400 and response.headers.get('Retry-After')):
        with Session() as db:
            state=db.scalar(select(SyncState).where(SyncState.name=='history').with_for_update())
            state.failures+=1
            state.next_request=datetime.utcnow()+timedelta(seconds=retry_seconds(response.headers.get('Retry-After'),state.failures,datetime.utcnow()))
            db.commit()
    response.raise_for_status()
    values=validate_history(response.json(),history_cutoff(date.today()),date.today())
    with Session() as db:
        raw=archive(db,'MFAPI',response.text,[])
        for offset in range(0,len(values),500):
            statement=insert(Nav).values([dict(code=code,day=d,value=v,raw_id=raw.id) for d,v in values[offset:offset+500]])
            db.execute(statement.on_conflict_do_nothing(index_elements=['code','day']))
        fund=db.get(Fund,code);db.flush();refresh_metrics(db,fund);fund.history_checked=datetime.utcnow();db.commit()
    return {'code':code,'observations':len(values),'source_end':str(values[-1][0])}


def run_audit(amc,sync=False,months=12,queue=False,nav_limit=20):
    name='amc_audit_requested:'+amc
    with Session() as db:
        before=audit(db,amc)
        archive(db,'AMC-AUDIT-BEFORE:'+amc,json.dumps(before),[]);db.commit()
    results={};errors=[]
    if sync:
        with Session() as db:
            changed=0
            for f in db.scalars(select(Fund)):
                if normalized(f.amc)!=normalized(amc): continue
                segment=category_segment(f.category)
                if f.segment!=segment: f.segment=segment;changed+=1
                refresh_metrics(db,f)
            db.commit();results['metadata_corrected']=changed
        with httpx.Client(timeout=90,follow_redirects=True,headers={'User-Agent':'MF Atlas/1.0'}) as client:
            stale=[r for r in before['funds'] if r['active'] and (not r['nav_end'] or r['nav_end']<str(date.today()-timedelta(days=14)))]
            with Session() as db:
                checked={f.code:max(f.history_checked or datetime.min,f.retry_after or datetime.min) for f in db.scalars(select(Fund)) if normalized(f.amc)==normalized(amc)}
            stale.sort(key=lambda r:checked[r['code']] or datetime.min)
            results['nav_deferred']=[r['code'] for r in stale[nav_limit:]]
            if results['nav_deferred']: errors.append(f"NAV source checks queued: {len(results['nav_deferred'])} records; daily retry rotates oldest checked first")
            for r in stale[:nav_limit]:
                try: results.setdefault('nav_rechecks',[]).append(repair_history(client,r['code']))
                except HistoryDataError as exc:
                    if str(exc).startswith(('No historical NAVs','Empty historical response')):
                        results.setdefault('nav_unavailable',[]).append({'code':r['code'],'reason':str(exc)})
                    else: errors.append(f"NAV {r['code']}: {exc}")
                except Exception as exc: errors.append(f"NAV {r['code']}: {exc}")
                finally:
                    # Rotate unavailable/error responses too, without marking history as complete.
                    with Session() as db:
                        fund=db.get(Fund,r['code']);fund.retry_after=max(fund.retry_after or datetime.min,datetime.utcnow()+timedelta(days=1));db.commit()
            for step in ('portfolios','ter','factsheets','scores'):
                print('Starting '+step+' for '+amc,flush=True)
                try:
                    with Session() as db:
                        if step=='portfolios': result=sync_portfolios(db,client=client,only_amc=amc,equity_only=False,months=months)
                        elif step=='ter': result=sync_ter(db,client=client,only_amc=amc,all_options=True,refresh=True)
                        elif step=='factsheets':
                            if normalized(amc)=='canararobecomutualfund':
                                results[step]={'status':'loaded_with_equity_portfolios'}
                                continue
                            elif normalized(amc)=='axismutualfund':
                                from app.axis_factsheet import sync_factsheet
                            elif normalized(amc)==normalized('Invesco Mutual Fund'):
                                from app.invesco_factsheet import sync_factsheet
                            elif normalized(amc)==normalized('Bandhan Mutual Fund'):
                                from app.bandhan_factsheet import sync_factsheet
                            elif normalized(amc) in ('quantmutualfund','360onemutualfund','jioblackrockmutualfund'):
                                from app.amc_factsheets import sync_factsheet
                            else:
                                results[step]={'status':'adapter_required'}
                                continue
                            result=sync_factsheet(db,client,amc)
                        else: result=calculate_scores(db,only_amc=amc)
                        results[step]=result
                        if result.get('errors'): errors.append(step+': '+str(result['errors'])+' source errors (see portfolio source job)')
                        print(step+': '+json.dumps(result),flush=True)
                except Exception as exc: errors.append(step+': '+str(exc)); print(errors[-1],flush=True)
    with Session() as db:
        report=audit(db,amc);report['before']=before['summary'];report['operations']=results;report['sync_errors']=errors
        raw=archive(db,'AMC-AUDIT:'+amc,json.dumps(report),errors)
        if queue or db.get(Job,name):
            job=db.get(Job,name) or Job(name=name);job.finished_at=datetime.utcnow();job.last_success=job.finished_at;job.last_error='; '.join(errors) or None;db.add(job)
        db.commit();report['raw_id']=raw.id
    print(json.dumps({k:v for k,v in report.items() if k!='funds'},indent=2),flush=True)
    return report


def write_report(report,directory):
    folder=Path(directory)/normalized(report['amc']);folder.mkdir(parents=True,exist_ok=True)
    summary=report['summary'];before=report.get('before',{})
    lines=[f"# {report['amc']} — data audit",'',f"Checked {report['as_of']}. Counts include plan and option variants.",'', '| Data | Before | After |','|---|---:|---:|']
    for key in ('active','nav_present','nav_recent','portfolio_present','portfolio_valid','factsheet_present','ter_present','scored'):
        lines.append(f"| {key.replace('_',' ')} | {before.get(key,'—')} | {summary.get(key,'—')} |")
    lines+=['','## Sync results','', '```json',json.dumps(report.get('operations',{}),indent=2),'```','','## Outstanding source and calculation gaps','']
    lines.extend('- '+item for item in report.get('sync_errors',[])+report['limitations'])
    lines+=['','Full per-fund evidence, source URLs, dates and score reasons are in `audit.json`.','', '| Code | Fund | Data gaps | Score reasons |','|---|---|---|---|']
    for row in report['funds']:
        if row['active'] and (row['gaps'] or row['score_reasons']):
            values=[row['code'],row['name'],'; '.join(row['gaps']),'; '.join(row['score_reasons'])]
            lines.append('| '+' | '.join(v.replace('|','/').replace('\n',' ') for v in values)+' |')
    for filename,content in [('audit.json',json.dumps(report,indent=2)),('REPORT.md','\n'.join(lines)+'\n')]:
        temporary=folder/(filename+'.tmp');temporary.write_text(content);temporary.replace(folder/filename)


def retry_requested_audits():
    from app.sync_jobs import amc_audit_due
    with Session() as db:
        requested=[j.name for j in db.scalars(select(Job).where(Job.name.like('amc_audit_requested:%')).order_by(Job.name)) if amc_audit_due(j)]
    errors=[]
    for name in requested:
        amc=name.split(':',1)[1]
        try:
            report=run_audit(amc,sync=True,months=2,nav_limit=5)
            errors.extend(report.get('sync_errors',[]))
            if directory:=os.getenv('AMC_AUDIT_REPORT_DIR'): write_report(report,directory)
        except Exception as exc:
            message=f'{amc}: {exc}'
            errors.append(message)
            with Session() as db:
                job=db.get(Job,name);job.last_error=message;job.finished_at=datetime.utcnow();db.commit()
            print(message+'; continuing to next house',flush=True)
    return {'houses':len(requested),'errors':errors}


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    scope=parser.add_mutually_exclusive_group(required=True)
    scope.add_argument('--amc');scope.add_argument('--all',action='store_true')
    parser.add_argument('--sync',action='store_true');parser.add_argument('--queue',action='store_true');parser.add_argument('--months',type=int,choices=range(1,25),default=12)
    parser.add_argument('--resume',action='store_true');parser.add_argument('--output-dir')
    parser.add_argument('--nav-limit',type=int,choices=range(1,101),default=20)
    args=parser.parse_args(argv)
    with Session() as db:
        houses=[args.amc] if args.amc else list(db.scalars(select(Fund.amc).where(Fund.active.is_(True),Fund.amc.is_not(None)).distinct().order_by(Fund.amc)))
        # Start with the previously requested houses, then continue alphabetically.
        if args.all: houses.sort(key=lambda name:({'quantmutualfund':0,'360onemutualfund':1}.get(normalized(name),2),name))
    completed=[];failed=[]
    def checkpoint(status,amc=None,index=None):
        if not args.output_dir: return
        folder=Path(args.output_dir) if args.all else Path(args.output_dir)/normalized(args.amc);folder.mkdir(parents=True,exist_ok=True)
        state={'status':status,'current_amc':amc,'house_index':index,'house_count':len(houses),'completed':completed,'failed':failed,'updated_at':datetime.utcnow().isoformat()+'Z'}
        temporary=folder/'batch_status.json.tmp';temporary.write_text(json.dumps(state,indent=2));temporary.replace(folder/'batch_status.json')
    for index,amc in enumerate(houses,1):
        checkpoint('running',amc,index)
        try:
            with Session() as db:
                job=db.get(Job,'amc_audit_requested:'+amc)
                recent=args.resume and job and not job.last_error and job.last_success and job.last_success>datetime.utcnow()-timedelta(days=25)
                raw=db.scalar(select(Raw).where(Raw.source=='AMC-AUDIT:'+amc).order_by(Raw.id.desc()).limit(1)) if recent else None
                report=json.loads(raw.payload) if raw else None
            print(f'AMC {index}/{len(houses)}: {amc}'+(' — retained checkpoint' if report else ''),flush=True)
            if not report: report=run_audit(amc,args.sync,args.months,args.queue,args.nav_limit)
            if args.output_dir: write_report(report,args.output_dir)
            completed.append({'amc':amc,'sync_errors':report.get('sync_errors',[])})
        except Exception as exc:
            failed.append({'amc':amc,'error':str(exc)})
            print(f'{amc}: {exc}; continuing to next house',flush=True)
            if not args.all: raise
    checkpoint('finished')
    return {'completed':len(completed),'errors':failed+[row for row in completed if row['sync_errors']]}

if __name__=='__main__':
    import sys
    from app.sync_jobs import main as sync_main
    sync_main(['audit',*sys.argv[1:]])
