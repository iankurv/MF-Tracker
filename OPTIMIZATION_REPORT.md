# Optimization and sync verification — 4 October 2026

## Outcome

Reviewed the backend, frontend, adapters, analytical calculations, migrations, Docker services and existing tests. Applied targeted changes to repeated queries, sync orchestration, ingestion integrity and deployment startup. Preserved scoring formulas, financial calculation versions, source adapters, UI flows and retained evidence. No dependency was added.

## Changes

- Centralized runnable jobs in `backend/app/sync_jobs.py`; extracted NAV implementations into `nav_sync.py` and kept scheduling in `scheduled_sync.py`.
- Added independent one-off Docker jobs, shared job locking, explicit lock release, attempt timestamps, automatic retries and input-driven score refreshes.
- Kept daily NAV and heartbeat loops independent of lengthy disclosure/audit work. Retained provider cooldowns and bootstrap checkpoints.
- Removed the obsolete `app.worker` implementation, the unused old score refresh wrapper and unused imports. Historical audits and source archives were preserved.
- Protected the active universe from invalid and partial current feeds; refreshed new funds' NAV metrics with current imports and recent bootstrap.
- Loaded shared benchmark histories once per scoring pass; fetched only latest score records; replaced quadratic percentile scanning with equivalent binary searches; aggregated benchmark coverage counts in one query.
- Added disclosure and score query indexes and nullable job attempt columns. Fixed fresh installation of migration 006. Migration 007 is additive.
- Separated migrations from API process startup. API, worker and one-off jobs share one backend image. Added restart policies, an environment example and independent job/deployment documentation in `SYNC.md`.
- Data Health now lists every job and uses actual database-scoped advisory locks to report running work.

## Verified preservation before resuming sync

Row counts and aggregate content fingerprints matched exactly before and after deployment for all eleven evidence/state tables. The fingerprint includes every column of every row (sum of row-content hashes plus row count), not just selected financial fields.

| Table | Preserved rows |
|---|---:|
| Funds | 11,628 |
| NAV observations | 5,153,882 |
| Raw source archives | 6,299 |
| Disclosures | 33,260 |
| Scores | 26,697 |
| Benchmark mappings | 106,128 |
| Benchmark observations | 524 |
| Benchmarks | 7 |
| Excluded schemes | 4,560 |
| Saved scenario revisions | 3 |
| Provider sync states | 3 |

The migration also preserved existing job success/error fields; new attempt timestamps started as null. The full pre-upgrade PostgreSQL backup is retained locally at `tmp/mf-before-optimization-20261004.dump` (about 1 GB). Temporary backups and downloaded files are excluded from Git and application builds.

Eight API responses matched the baseline exactly: AMC list, categories, benchmark coverage, first 100 funds, top 100 sorted scores, category shortlist, fund details and saved scenario list.

A separate read-only check recalculated NAV metrics for all **9,104 active schemes** and found **zero differences** from stored values. No metric rewrite was necessary.

## Measured scoring improvement

A read-only run captured the score inserts without executing them and compared the old and optimized calculation against the same database evidence.

| Measure | Before | After |
|---|---:|---:|
| Eligible records | 3,089 | 3,089 |
| Available scores | 1,416 | 1,416 |
| Database queries | 18,537 | 9,273 |
| Runtime in this run | 26.965 seconds | 20.988 seconds |

Every proposed score record, including components and missing-data reasons, matched exactly. Queries fell about 50%; this run was about 22% faster. These timings are a local measurement, not a deployment throughput guarantee.

## Checks completed

- 83 backend tests passed, including real PostgreSQL tests in a disposable database; 18 frontend tests passed.
- Fresh database migrated from empty to revision 007 successfully; the existing database upgraded successfully.
- Real PostgreSQL tests verified same-job exclusion, conflicting research-job exclusion, concurrent independent NAV work, explicit lock release after errors, and standalone NAV import/metric calculation.
- Standalone `metrics` and `active_equity_scores` containers completed against the isolated database. `current --due` correctly honored the live schedule without an extra provider request.
- Browser checks passed: explorer table, score sorting, fund details and duration chart, fund comparison, category shortlist, saved scenario loading and fresh analysis, benchmark comparison, Data Health. No browser errors were reported.
- No new scenario revisions were saved during browser checks. The three existing revisions remained intact.
- The disposable verification database was removed. The normal API, web and background worker are running.

## Source status and remaining deployment limits

The restarted worker completed a research-score refresh. The AMFI TER request encountered `Server disconnected without sending a response`; previous TER observations were retained, the failure is visible in Data Health, and the worker will retry after its cooldown. This external source failure did not stop scoring or the other jobs.

Existing missing provider data, unverified official benchmark return series, short fund histories and unavailable score components remain explicit gaps. Optimization does not invent values or promise full provider coverage. Regular sync may add or update records after the preservation comparison above.

Public deployment still needs authenticated HTTPS access; the current application has no user accounts or authorization for import/scenario endpoints. Default network bindings remain localhost. Configure deployment credentials and backups as described in `SYNC.md` before exposing it publicly.
