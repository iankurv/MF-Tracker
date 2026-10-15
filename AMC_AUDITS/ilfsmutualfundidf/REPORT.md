# IL&FS Mutual Fund (IDF) — data audit

Checked 2026-10-14T17:27:42.862883Z. Counts include plan and option variants.

| Data | Before | After |
|---|---:|---:|
| active | 12 | 12 |
| nav present | 12 | 12 |
| nav recent | 3 | 3 |
| portfolio present | 5 | 5 |
| portfolio valid | 0 | 0 |
| factsheet present | 0 | 0 |
| ter present | 0 | 0 |
| scored | 0 | 0 |

## Sync results

```json
{
  "metadata_corrected": 0,
  "nav_deferred": [
    "142700",
    "142701",
    "142702",
    "129288"
  ],
  "nav_rechecks": [
    {
      "code": "130567",
      "observations": 10,
      "source_end": "2024-03-31"
    }
  ],
  "nav_unavailable": [
    {
      "code": "129286",
      "reason": "No historical NAVs in requested date range"
    },
    {
      "code": "129287",
      "reason": "No historical NAVs in requested date range"
    },
    {
      "code": "130565",
      "reason": "No historical NAVs in requested date range"
    },
    {
      "code": "130566",
      "reason": "No historical NAVs in requested date range"
    }
  ],
  "portfolios": {
    "scope": "all",
    "months": 2,
    "sources_checked": 1,
    "sources_discovered": 1,
    "documents": 2,
    "funds_loaded": 0,
    "unmatched": 1,
    "errors": 1,
    "market_caps": 5427
  },
  "ter": {
    "month": "10-2026",
    "requested_months": [
      "10-2026",
      "09-2026"
    ],
    "eligible": 0,
    "loaded": 0,
    "missing": 0
  },
  "factsheets": {
    "status": "adapter_required"
  },
  "scores": {
    "version": "fund-universe-1.0-category-reference",
    "as_of": "2026-10-13",
    "candidates": 0,
    "scored": 0
  }
}
```

## Outstanding source and calculation gaps

- NAV source checks queued: 4 records; daily retry rotates oldest checked first
- portfolios: 1 source errors (see portfolio source job)
- Category references remain provisional; official scheme benchmark verification is not inferred from data presence.
- Debt credit quality, duration and liquidity; passive AUM/liquidity; hybrid allocation stability still have unimplemented score components.
- Short inception histories and small peer groups cannot be fixed by fabricating observations.
- IDCW requires distributions for total-return scoring.
- Holdings HHI is per security; consolidated issuer groups still require issuer identity data.

Full per-fund evidence, source URLs, dates and score reasons are in `audit.json`.

| Code | Fund | Data gaps | Score reasons |
|---|---|---|---|
| 129286 | IL&FS Infrastructure Fund Series 1B | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 129287 | IL&FS Infrastructure Debt Fund Series 1A | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 129288 | IL&FS Infrastructure Debt Fund Series 1C | Source NAV is stale; verify whether option still publishes NAV; Net holdings total outside 95–105% of NAV; Portfolio older than 60 days; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns; Invalid historical portfolios excluded: 2020-04-30, 2020-05-31, 2020-06-30, 2020-07-31, 2020-08-31, 2020-09-30 | Current score model does not support this plan/option/category |
| 130565 | IL&FS Infrastructure Debt Fund Series 1A | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 130566 | IL&FS Infrastructure Fund Series 1B | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 130567 | IL&FS Infrastructure Debt Fund Series 1C | Source NAV is stale; verify whether option still publishes NAV; Net holdings total outside 95–105% of NAV; Portfolio older than 60 days; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns; Invalid historical portfolios excluded: 2020-04-30, 2020-05-31, 2020-06-30, 2020-07-31, 2020-08-31, 2020-09-30 | Current score model does not support this plan/option/category |
| 142700 | IL&FS Infrastructure Debt Fund-3, Series 3-A | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 142701 | IL&FS Infrastructure Debt Fund-3, Series 3-A | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 142702 | IL&FS Infrastructure Debt Fund-3, Series 3-A | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148397 | IL&FS Infrastructure Debt Fund Series 2A | Net holdings total outside 95–105% of NAV; Portfolio older than 60 days; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns; Invalid historical portfolios excluded: 2020-04-30, 2020-05-31, 2020-06-30, 2020-07-31, 2020-08-31, 2020-09-30 | Current score model does not support this plan/option/category |
| 148398 | IL&FS Infrastructure Debt Fund Series 2B | Net holdings total outside 95–105% of NAV; Portfolio older than 60 days; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns; Invalid historical portfolios excluded: 2020-04-30, 2020-05-31, 2020-06-30, 2020-07-31, 2020-08-31, 2020-09-30 | Current score model does not support this plan/option/category |
| 148399 | IL&FS Infrastructure Debt Fund Series 2C | Net holdings total outside 95–105% of NAV; Portfolio older than 60 days; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns; Invalid historical portfolios excluded: 2020-04-30, 2020-05-31, 2020-06-30, 2020-07-31, 2020-08-31, 2020-09-30 | Current score model does not support this plan/option/category |
