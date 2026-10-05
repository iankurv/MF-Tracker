# NJ Mutual Fund — data audit

Checked 2026-10-03T04:07:49.093246Z. Counts include plan and option variants.

| Data | Before | After |
|---|---:|---:|
| active | 15 | 15 |
| nav present | 15 | 15 |
| nav recent | 15 | 15 |
| portfolio present | 10 | 13 |
| portfolio valid | 8 | 8 |
| ter present | 14 | 14 |
| scored | 8 | 8 |

## Sync results

```json
{
  "metadata_corrected": 0,
  "nav_deferred": [],
  "portfolios": {
    "scope": "all",
    "months": 12,
    "sources_checked": 1,
    "sources_discovered": 1,
    "documents": 25,
    "funds_loaded": 9,
    "unmatched": 1,
    "errors": 0,
    "market_caps": 5427
  },
  "ter": {
    "month": "10-2026",
    "requested_months": [
      "10-2026",
      "09-2026"
    ],
    "eligible": 14,
    "loaded": 14,
    "missing": 0
  },
  "factsheets": {
    "status": "adapter_required"
  },
  "scores": {
    "version": "fund-universe-1.0-category-reference",
    "as_of": "2026-10-02",
    "candidates": 14,
    "scored": 8
  }
}
```

## Outstanding source and calculation gaps

- Category references remain provisional; official scheme benchmark verification is not inferred from data presence.
- Debt credit quality, duration and liquidity; passive AUM/liquidity; hybrid allocation stability still have unimplemented score components.
- Short inception histories and small peer groups cannot be fixed by fabricating observations.
- IDCW requires distributions for total-return scoring.
- Holdings HHI is per security; consolidated issuer groups still require issuer identity data.

Full per-fund evidence, source URLs, dates and score reasons are in `audit.json`.

| Code | Fund | Data gaps | Score reasons |
|---|---|---|---|
| 149264 | NJ Balanced Advantage Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; Invalid historical portfolios excluded: 2022-09-30, 2022-10-31, 2022-11-30, 2022-12-31, 2023-01-31, 2023-02-28, 2023-03-31, 2025-11-30, 2025-12-31, 2026-01-31, 2026-02-28, 2026-03-31 | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 149266 | NJ Balanced Advantage Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; Invalid historical portfolios excluded: 2022-09-30, 2022-10-31, 2022-11-30, 2022-12-31, 2023-01-31, 2023-02-28, 2023-03-31, 2025-11-30, 2025-12-31, 2026-01-31, 2026-02-28, 2026-03-31 | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 150366 | NJ Arbitrage Fund | Net holdings total outside 95–105% of NAV; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; Invalid historical portfolios excluded: 2022-08-31, 2022-09-30, 2022-10-31, 2022-11-30, 2022-12-31, 2023-01-31, 2023-02-28, 2023-03-31, 2025-11-30, 2025-12-31, 2026-01-31, 2026-02-28, 2026-03-31, 2026-08-31 | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 150367 | NJ Arbitrage Fund | Net holdings total outside 95–105% of NAV; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; Invalid historical portfolios excluded: 2022-08-31, 2022-09-30, 2022-10-31, 2022-11-30, 2022-12-31, 2023-01-31, 2023-02-28, 2023-03-31, 2025-11-30, 2025-12-31, 2026-01-31, 2026-02-28, 2026-03-31, 2026-08-31 | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 150368 | NJ Overnight Fund | Net holdings total outside 95–105% of NAV; Portfolio older than 60 days; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; Invalid historical portfolios excluded: 2025-11-30, 2025-12-31, 2026-01-31, 2026-02-28, 2026-03-31 | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 150369 | NJ Overnight Fund | Net holdings total outside 95–105% of NAV; Portfolio older than 60 days; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; Invalid historical portfolios excluded: 2025-11-30, 2025-12-31, 2026-01-31, 2026-02-28, 2026-03-31 | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 151609 | NJ ELSS Tax Saver Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 151611 | NJ ELSS Tax Saver Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 151917 | NJ Flexi Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; Invalid historical portfolios excluded: 2025-11-30, 2025-12-31, 2026-01-31, 2026-02-28, 2026-03-31 |  |
| 151920 | NJ Flexi Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; Invalid historical portfolios excluded: 2025-11-30, 2025-12-31, 2026-01-31, 2026-02-28, 2026-03-31 |  |
| 152116 | NJ Overnight Fund | Net holdings total outside 95–105% of NAV; Portfolio older than 60 days; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns; Invalid historical portfolios excluded: 2025-11-30, 2025-12-31, 2026-01-31, 2026-02-28, 2026-03-31 | Current score model does not support this plan/option/category |
| 154451 | NJ Momentum Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154452 | NJ Momentum Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154456 | NJ Value Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154458 | NJ Value Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
