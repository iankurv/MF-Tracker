# MF Atlas: current state and phased delivery

Audit: 19 September 2026. Based on project source, previous build-task context,
local API responses and runnable tests. Phase 0 and Phase 1 are now implemented;
later phases remain planned below.

## Verified current state

- Docker: PostgreSQL and API healthy; web and scheduled worker running.
- Local API snapshot at 15:39 UTC: 14,006 schemes, 490,469 NAV observations,
  284 schemes with history checked (2.0%), 13,722 pending, 23 awaiting retry.
- Latest stored NAV date: 2026-09-19. Neither source reported a current error
  or provider cooldown. These counts change as the worker runs.
- FastAPI, SQLAlchemy, Alembic and PostgreSQL backend; static JavaScript/CSS
  frontend served by Nginx. This implementation is not Next.js.
- Search, category/segment filters, sorting, pagination, fund details and charts.
- Growth-option 1/3/5/10-year returns when sufficient observations exist;
  observed-history drawdown and monthly volatility after 36 monthly returns.
- Comparison of 2–4 Growth funds on shared dates, ₹10,000 growth charts,
  period selection and browser-local watchlists.
- Daily AMFI current NAV schedule at 23:30 IST; separate MFAPI history loop,
  persistent checkpoints, retry handling, source cooldowns and worker lock.
- History requests currently cover five years plus a ten-day buffer; existing
  older records remain. Requests use date parameters and 500-row insert batches.
- Sync progress, data health, raw-response archives and validation.
- Manual TRI CSV import for NIFTY Midcap 150 TRI and NIFTY 500 TRI; selected
  reference-index charts and excess returns. Official mappings are not verified.
- Benchmark mapping, disclosure and score tables exist; their presence does
  not mean automated ingestion or scoring is implemented.
- 13 Python tests and 13 Node tests pass. Live UI and benchmark import were
  not exercised in this audit.

Rolling 3/5-year benchmark analysis was staged by an earlier task under
`/private/tmp/mf-benchmark-phase.ZeP1Ff`, but its rolling module and tests are
absent from this project. Review the staged changes before integration.

## Why initial loading is slow

The active scheduler requests one scheme every 60–70 seconds, with a ten-second
polling loop and request/processing overhead. At that configured spacing,
13,722 remaining schemes alone need roughly 9.5–11.1 days before overhead or
cooldowns. Reducing the returned dates does not reduce the scheme request count.

The README still describes the legacy 15-second worker and six-hour refresh;
Compose actually starts `app.scheduled_sync`. Some UI/docs also still say
benchmark comparison is unavailable or describe completion as full history.
These statements need alignment with the implemented behavior.

## Phases and completion criteria

| Phase | Work | Complete when |
| --- | --- | --- |
| 0 — Baseline and source compatibility (implemented) | Preserved existing data; reconciled docs/status wording; validated the current AMFI bulk history format and identifiers. | Current and history headers parse, and the UI distinguishes recent from five-year coverage. |
| 1 — Fast initial data (implemented) | Import the latest 31 days through one AMFI all-scheme report; retain provenance and safe reruns. Add 1M comparisons and explicit recent coverage. | Official endpoint pilot returned the expected report; automated import is idempotent and does not mark long history complete. |
| 2 — Useful long-term research | Prioritize requested/watchlisted funds for five-year history; then expand to relevant Growth cohorts. Keep daily AMFI updates and low-priority background repair. | Selected funds become research-ready without waiting for every scheme; requests preserve provider cooldowns. |
| 3 — Benchmark consistency | Review staged rolling analysis; load verified TRI histories and effective-dated mappings; add 3/5-year rolling excess and beat frequency. | Fund/index windows and dates align; insufficient history is withheld and official vs selected references are distinct. |
| 4 — Disclosures and fund checks | Add sourced TER, AUM, exit load, risk-o-meter, holdings and manager data, starting with one category. Include dates and missing-data flags. | One category has traceable, refreshable disclosure coverage and portfolio/cost checks. |
| 5 — Category-specific analytics and scores | Define equity/debt/passive checks, peer cohorts and versioned weights; expose score components, coverage and exclusions. | Scores use validated inputs, missing data cannot improve ranks, and outputs are reproducible. |
| 6 — Reliability and broader release | Integration/browser checks, restore verification, freshness monitoring, import diagnostics and performance checks; expand category coverage. | Restart/resume/restore work and stale or partial data remains visible. |

## Recommended one-time loading approach

Interpret “one month” as the latest available month of daily observations.
Keep all history already stored; the bootstrap is additive.

1. Reuse AMFI's complete current NAV report for the fund universe and latest NAV.
2. Pilot one AMC's historical report for a one-month date window. Verify actual
   download format, scheme coverage, dates, identifiers and duplicate behavior.
   AMFI advertises historical downloads up to 90 days with a mutual-fund selector;
   the number of reports and achievable runtime still need measurement.
3. If the pilot confirms multiple schemes per report, iterate AMC reports with
   conservative pacing. This reduces request count compared with one request
   per scheme. Do not assume an undocumented single all-scheme history endpoint.
4. Reuse archive/validation and batched database inserts, but inspect the history
   format before reusing the current-feed parser. Persist per-report checkpoints;
   reject malformed responses and explicitly handle conflicting stored values.
5. Track bootstrap coverage separately from long-history completion. A month
   must not set the existing five-year completion flag or hide queued deep history.
6. Use MFAPI date-filtered requests as fallback for selected schemes and gaps.
   Preserve source cooldowns and coordinate with the active worker.
7. After validation, save a local database snapshot so a rebuild/restore does
   not repeat the initial download. Subsequent runs only repair missing data.

Do not promise a bulk-import runtime until the pilot measures response size,
scheme coverage and parsing/insertion time. Avoid accelerating the existing
worker merely by removing its provider protections.

A month supports recent NAV charts and observed-period cumulative comparisons.
It cannot supply 1/3/5-year returns, rolling consistency or the current minimum
history for volatility. Add a 1M view because current comparison presets begin
at 6M; label shorter actual coverage rather than inventing an exact-month return.

If “one month” instead means **one observation per month over five years**, use
month-end samples as a separate analysis mode. Sampling after a full download
saves storage/processing, not upstream requests; monthly observations miss
intramonth drawdowns and need a disclosed monthly return-alignment methodology.

## Source verification and immediate dependency

- AMFI historical download: https://www.amfiindia.com/net-asset-value/nav-download
  advertises a maximum 90-day window and says the old format is available only
  until 30 September 2026. Validate the replacement format before relying on
  the current hard-coded endpoint/parser beyond that date.
- AMFI historical views: https://www.amfiindia.com/net-asset-value/nav-history
- MFAPI documentation entry: https://www.mfapi.in/

Recommended next implementation: Phase 2, beginning with watchlist/requested-fund
priority in the existing five-year queue.
