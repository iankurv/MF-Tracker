# Sync jobs and deployment

All scheduled and manual sync operations use `backend/app/sync_jobs.py`. Provider adapters stay in their existing modules. The scheduler (`scheduled_sync.py`) decides when to run jobs; the common runner supplies locking, attempt timestamps and error reporting. The obsolete `app.worker` implementation has been removed.

## Run independently

Build the backend, start PostgreSQL, and apply migrations first:

```sh
docker compose build api
docker compose up -d db
docker compose run --rm migrate
docker compose run --rm --no-deps sync list
```

The `sync` service is a one-off container and does not require the API, web server, or scheduler to be running. Each command exits when that unit of work finishes. It uses the same database, checkpoints, provider cooldowns and source adapters as the scheduled worker.

| Job | Command suffix | Work / normal schedule |
|---|---|---|
| Current NAV | `current` | AMFI current universe and derived NAV metrics; daily at 23:30 India time, catching up on missed runs |
| Fund history | `history` | One eligible MFAPI fund per invocation; persisted 60–70 second request spacing, plus provider cooldowns |
| Recent bootstrap | `bootstrap_1m` | One-time recent month; refreshes metrics without marking full history complete |
| Five-year bootstrap | `bootstrap_5y` | Resumable AMFI windows of at most 90 days; retains existing older NAVs |
| NAV metrics | `metrics` | Recalculate supported returns, volatility and drawdown from stored NAVs, without network access |
| References | `benchmarks_5y` | Refresh reference series and effective-dated mappings; normally daily |
| Holdings | `portfolios` | Monthly portfolio snapshots, concentration, sectors, cap exposure and mandate checks; equity only, latest two months by default |
| Costs | `ter` | AMFI TER observations; daily due runs re-fetch the available month for all recognized plan/options, including IDCW |
| Scores | `active_equity_scores` | Recalculate **all supported fund families** from stored evidence; legacy job name retained for existing checkpoints |
| Costs + scores | `research` | Run TER then scores, in that order |
| Queued houses | `amc_audits` | Retry only previously queued AMC audits, including their NAV, holdings, TER and factsheet adapters |
| Selected audit | `audit --amc "Jio BlackRock Mutual Fund" --sync --queue --months 2 --nav-limit 5 --output-dir /reports` | Existing detailed audit/report workflow, now using the same job protection |

Prefix every suffix with `docker compose run --rm --no-deps sync`. For example:

```sh
docker compose run --rm --no-deps sync metrics
docker compose run --rm --no-deps sync active_equity_scores
docker compose run --rm --no-deps sync portfolios --amc "Bandhan Mutual Fund" --months 12
docker compose run --rm --no-deps sync portfolios --all-options
docker compose run --rm --no-deps sync ter --amc "Invesco Mutual Fund" --all-options --refresh
```

`--due` makes manual research jobs respect their stored schedule. NAV and bootstrap jobs always honor scheduling, completion checkpoints and provider cooldowns. A history invocation processes at most one fund; repeat it from an external scheduler if using individual containers. A targeted AMC refresh does not mark the whole universe as refreshed. Use `sync audit` for selected audits; the `python -m app.amc_audit`, `app.portfolio_sync`, and `app.score_sync` entry points also route through the common runner.

## Automatic scheduling and dependencies

The default deployment runs one persistent `worker`. Daily NAV, history repair, bootstrap, research and heartbeat checks have separate loops. Research checks again at least every five minutes while idle, so failures and data changes do not need a worker restart or another successful NAV download. Source requests can take longer; their checkpoints remain durable.

Research runs reference benchmarks, holdings, TER, scores, then queued AMC audits. Scores are refreshed after a daily run or when a completed NAV, metric, reference, holdings, TER or audit job is newer than the scoring attempt's start. Comparing against the start also catches updates arriving during a score calculation. A long AMC audit never blocks daily NAV refresh or the worker heartbeat.

The default full holdings refresh is every 25 days. Source errors are retained and retried automatically: holdings and AMC maintenance wait a day; other research jobs and failed bootstraps wait at least an hour. Existing per-fund failures still defer only that fund (one hour for fetch errors, 24 hours for invalid history). HTTP 429/403 and provider Retry-After responses retain their source-wide cooldown, including across restarts. Bootstrap checkpoints advance only after committed imports.

PostgreSQL advisory locks prevent duplicate job execution. Research jobs share a second lock because they update related evidence; NAV jobs remain independent. Targeted AMC history repairs share the history lock and request cooldown. Locks are explicitly released before pooled database connections are returned. Contention returns `busy` and a nonzero CLI exit code so external schedulers can retry. Partial source failures also exit nonzero while retaining committed checkpoints. `not_due` is a successful no-op.

Data Health lists every job, its last success, recorded error and actual running lock state. Job attempt start/finish times are available from `/api/sync-progress`; the scheduler heartbeat is separate from a one-off job's running state.

## Data preservation

Migrations add job timestamps and query indexes; they do not delete or rewrite financial evidence. Current-feed validation happens before deactivation. A partial feed can update recognized funds but cannot deactivate schemes omitted by a parsing failure. Monthly disclosures, raw archives, old NAVs, exclusions and saved scenario revisions remain stored. The UI and score queries select the latest applicable evidence without deleting history.

Missing disclosures, insufficient inception history and unimplemented score components remain explicit gaps. Scheduling does not fabricate them or convert unknown exposures into zero. Each AMC adapter still enforces its existing parsing/validation rules.

## Deployment modes

For the built-in scheduler:

```sh
docker compose up -d --build
docker compose logs -f worker
```

Migrations now run in a separate one-off `migrate` service before API and worker startup. They are no longer run by every API process. Backend services use the same `mftracker-backend` image. Database, API, web and worker have restart policies; PostgreSQL remains in the named `database` volume. Keep the Compose project name stable when moving a deployment so it does not accidentally select a different empty volume.

For an external scheduler, omit/stop `worker` and run the individual `sync` commands on your deployment platform. Apply migrations before releasing jobs. Sequence `metrics` after bulk imports and `active_equity_scores` after manual input refreshes, or keep the built-in worker enabled to detect completed input jobs. Never schedule multiple orchestration systems to run unprotected custom import scripts.

The web proxy refreshes the API service address through Docker's embedded DNS
every ten seconds, allowing API container replacement without retaining an old
address. Adapt the resolver if deploying Nginx outside the Compose network.

Copy `.env.example` for a new deployment and configure the database connection and password. An existing PostgreSQL volume retains its original password; changing the environment alone does not rotate it. For an external database set `DATABASE_URL`, apply `alembic upgrade head`, and run API/jobs against that database. Local ports remain bound to loopback by default. Public deployment still needs an authenticated HTTPS entry point; the current application has no user accounts or access control for saved scenarios and import endpoints.

Back up before upgrades:

```sh
docker compose exec -T db pg_dump -U tracker -d tracker -Fc > tracker-backup.dump
```

Restore only into an explicitly selected empty recovery database and validate it before switching the application. Container rebuilds preserve the named volume. Do not use `docker compose down -v` to upgrade.

## Verification

```sh
docker compose run --rm --no-deps api python -m unittest discover -s tests
node --test frontend/tests/*.test.mjs
```

The PostgreSQL integration tests are opt-in. Set `SYNC_TEST_DATABASE_URL` to an isolated database whose name starts with `mf_optimization_check_`, migrate it, then run the tests. They validate real locks and imports using a controlled source response. Never point this test setting at the application database.

## Research Score rollback — 14 October 2026

Only the original provisional model, `fund-universe-1.0-category-reference`, is
calculated and displayed. Its scoring, research metrics and category-reference
loader have been restored to commit `b69a67e`. The candidate model, its validation
API/UI and its four manual staging/validation jobs have been removed. No new
score or validation job should be scheduled from the retired rollout plans.

Existing provisional score records are retained without forced recalculation.
Future ordinary refreshes use the restored original calculation. Candidate-only
records are backed up locally before removal. Existing NAV, TER, holdings,
benchmark series, mappings and raw evidence are retained.

Rollback verification: 3,299 candidate records removed after backup; all 59,540
older provisional score rows retained with identical before/after SHA-256 hashes
(58,397 universe-model rows and 1,143 older active-equity provisional rows).
The only active score calculator remains the universe provisional model. Backup
and verification files are in the rollback folder below. The three calculation
files exactly match the original commit. 86 backend and 21 frontend tests passed;
two optional PostgreSQL tests were not rerun in this rollback. Live API/proxy
checks confirmed the original score, original metrics, absent candidate fields
and validation endpoint, 11 registered jobs and a healthy worker.

The API no longer mounts the retired validation-report directory. Worker and
standalone sync containers still mount AMC reports for their ordinary maintenance.
The previous upgrade plans and code are recoverable from the rollback archive
under `tmp/research-score-rollback-20261014-191507/`. Stored source evidence under
`AMC_AUDITS/research_foundations/` is an inactive archive, not an active workflow.

## Job lifecycle

Data Health shows seven automatic jobs (`current`, `history`, `benchmarks_5y`,
`portfolios`, `ter`, `active_equity_scores`, `amc_audits`), two one-time setup jobs
(`bootstrap_1m`, `bootstrap_5y`), and two manual tools (`metrics`, `audit`). Completed
setup and idle manual tools are collapsed; a running manual job remains prominent.
A worker heartbeat is not proof of a download: running status uses job locks.

The duplicate Compose audit service stays removed. Use
`docker compose run --rm --no-deps sync audit ...` for selected audit work.
Queued AMC maintenance remains necessary for factsheet adapters and prior repairs.
The bootstrap loop exits after successful checkpoints, retries temporary database
failures, and still initializes a new database or resumes an incomplete load.

## Scheduled-data verification — 14 October 2026

Daily `ter --due` runs now force a fresh current-available-month request and cover
all recognized plan/options. This includes the scheduler and an external daily
job using `--due`; standalone manual runs retain their cache and scope flags.
An integration test verifies an IDCW plan's changed TER is stored alongside its
previous observation. Scoring formulas are unchanged.

Verified 89 backend unit tests, three isolated PostgreSQL integration tests and
21 frontend tests. Live NAV, benchmark, TER and score jobs last succeeded on
14 October; two historical retries and AMC source gaps remain scheduled. The
54 existing AMC audit registrations remain intact. New houses enter universe
NAV/TER jobs automatically; selected factsheet/audit maintenance still needs an
explicit `sync audit --amc ... --sync --queue` registration and a supported adapter.

The inactive `AMC_AUDITS/research_foundations/` archive is Git-ignored and remains
on disk, alongside ignored local rollback backups. Keep Docker and its host awake
for scheduled work; `restart: unless-stopped` restores running services after a
Docker restart but does not turn on a sleeping or powered-off host.

## Source-failure safeguards — 15 October 2026

Queued AMC maintenance catches unexpected errors per house, preserves the previous
checkpoint, records the failed attempt and continues to later houses. A failed
house waits one day before retrying, even if it has never completed successfully.
The scheduler and batch runner use the same per-house eligibility check.

Workbook portfolio imports reject invalid weights, subtotal rows and totals
outside the existing 95–105% validation range before replacing a disclosure.
The downloaded evidence remains archived; valid previous snapshots remain in use.
A fund is counted as loaded only after its workbook transaction commits.

Verified 93 backend tests, including failure isolation, cooldown recovery, invalid
portfolio preservation, valid corrections and rollback accounting. Three opt-in
PostgreSQL tests were skipped in this pass (they passed on 14 October). No scoring
formula, live financial record or source URL was changed by this hardening.
HTTP access failures and unsupported AMC workbook layouts still need provider or
adapter fixes; a retry schedule cannot guarantee every source will respond.
