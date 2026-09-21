# MF Atlas — local Indian mutual fund tracker

## Run

Install and start Docker Desktop. In Terminal:

```sh
cd "/Users/iankurverma/Documents/MF Tracker"
docker compose up -d --build
docker compose logs -f worker
```

Open http://localhost:3000. API documentation: http://localhost:8000/docs.
The worker imports AMFI's current universe, performs a one-time recent import, then loads five years in AMFI's maximum 90-day all-scheme windows. MFAPI remains a per-fund gap repair source. No manual NAV download is required.

## Included
- Responsive fund screener, search, category filters, global sorting and pagination.
- Fund detail with NAV history and full-period 1/3/5/10-year returns.
- Drawdown and monthly-sampled volatility with a minimum 36 returns.
- PostgreSQL, SQLAlchemy, Alembic, immutable raw payload archives.
- Durable per-fund completion and retry timestamps; single-worker advisory lock.
- Current NAV refresh daily at 23:30 IST; database persists across container restarts.
- Provider 429 handling, bounded Retry-After support, delayed retries.
- Data health panel and explicit error/empty/loading states.
- Five-year category benchmark sync, effective-dated mappings, fund-detail comparison, and standalone comparison tool.

## Important scope
This fresh runnable foundation uses a lightweight HTML/CSS/JavaScript frontend served by Nginx, rather than introducing a Next.js build dependency. FastAPI and PostgreSQL retain the planned backend architecture.

Category-reference outperformance is not proof of outperformance against a scheme's declared benchmark. Overall scores remain unavailable pending verified scheme benchmarks, expense and portfolio disclosure ingestion.
IDCW NAV alone is not a total-return series; return calculations are restricted to Growth options.
Source coverage is the AMFI published universe, not a guarantee of every discontinued Indian scheme.
The historical source is MFAPI, not AMFI. No request rate can guarantee never encountering provider limits.

Raw payloads are stored separately from normalized NAVs. Partial current-feed parsing is recorded on the raw record. Historic inputs are validated before commit. Financial values use floating-point in this MVP; not suitable for transaction settlement.

## Operations
Docker and the Mac must stay running. Run `docker compose stop` to pause.
Use `docker compose up -d` to resume. Never use `down -v` unless intentionally deleting the database.
Bindings are localhost-only. Database is not published to the host; bundled password is for local development only.

Tests:
```sh
docker compose exec api python -m unittest discover -s tests
```

## Data and methodology
AMFI: https://www.amfiindia.com/net-asset-value/nav-download
MFAPI: https://www.mfapi.in/
Return formula: (last NAV / start NAV)^(365.25 / elapsed days) - 1.
A horizon requires an observation on/before its anniversary within seven days.
Drawdown uses all downloaded history. Metrics carry calculation version nav-1.0. Recent-only funds do not receive long-period returns or volatility.
Future scores must compare identical category/plan cohorts on a common date and disclose missing inputs.
