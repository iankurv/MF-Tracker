# MF Atlas — Indian mutual fund research

## Run

```sh
docker compose up -d --build
```

Open http://localhost:3000. API documentation: http://localhost:8000/docs.

The deployment contains PostgreSQL, a one-off migration service, FastAPI, a persistent sync worker, and the lightweight HTML/CSS/JavaScript frontend served by Nginx. Database records persist in the named volume across container rebuilds.

## Current workflows

- Fund explorer: fund-house/category/universe filters, return horizons, sortable research scores, watchlist and comparison.
- Comparison reports: structured data-only analysis and optional AI commentary with per-fund pros/cons, score attribution and cited web context. Setup: [COMPARISON_REPORT.md](COMPARISON_REPORT.md).
- Fund details: shared percentage-return charts, category references, rolling returns and risk metrics, dated holdings and portfolio quality.
- Category shortlist: comparable Direct Growth funds with explicit evidence gates.
- What-If portfolios: allocation analysis, same-month overlap, peer alternatives, historical scenarios and immutable saved revisions.
- Data Health: NAV coverage, source errors, worker heartbeat and independent job activity.
- Monthly holdings and factsheet adapters, retained raw sources and snapshots, AMFI TER, NAV history and benchmark references.

Scores rank comparable category/plan/option cohorts. Source coverage and calculation gaps remain explicit; provisional category references are not verified scheme benchmarks. IDCW NAV does not include distributions. Missing evidence is never fabricated.

## Sync and deployment

See [SYNC.md](SYNC.md) for all standalone jobs, schedules, dependencies, backups, external scheduler deployment and existing source limitations.

```sh
docker compose run --rm --no-deps sync list
docker compose run --rm --no-deps sync metrics
docker compose run --rm --no-deps sync active_equity_scores
```

These one-off Docker jobs run without the web UI, API or an AI session. The persistent worker uses the same jobs. Apply migrations first; an existing running deployment already has them applied.

For a new deployment configure `.env.example`. Localhost is the default binding. Public deployment requires authentication and HTTPS at the entry point; the current application does not implement user accounts or access control. Do not use `docker compose down -v` when upgrading.

## Checks

```sh
docker compose run --rm --no-deps api python -m unittest discover -s tests
node --test frontend/tests/*.test.mjs
```

Source/method details and previous research plans remain in the project documentation and `AMC_AUDITS`. The optimization verification record is in [OPTIMIZATION_REPORT.md](OPTIMIZATION_REPORT.md).
