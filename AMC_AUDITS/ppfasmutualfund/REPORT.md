# PPFAS Mutual Fund — data audit

Checked 2026-10-03T04:07:53.795489Z. Counts include plan and option variants.

| Data | Before | After |
|---|---:|---:|
| active | 12 | 12 |
| nav present | 12 | 12 |
| nav recent | 12 | 12 |
| portfolio present | 12 | 12 |
| portfolio valid | 6 | 12 |
| ter present | 12 | 12 |
| scored | 6 | 6 |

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
    "documents": 7,
    "funds_loaded": 12,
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
    "eligible": 12,
    "loaded": 12,
    "missing": 0
  },
  "factsheets": {
    "status": "adapter_required"
  },
  "scores": {
    "version": "fund-universe-1.0-category-reference",
    "as_of": "2026-10-02",
    "candidates": 12,
    "scored": 6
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
| 122639 | Parag Parikh Flexi Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 122640 | Parag Parikh Flexi Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 147481 | Parag Parikh ELSS Tax Saver Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 147482 | Parag Parikh ELSS Tax Saver Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 148958 | Parag Parikh Conservative Hybrid Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 148959 | Parag Parikh Conservative Hybrid Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 152109 | Parag Parikh Arbitrage Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152110 | Parag Parikh Arbitrage Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152464 | Parag Parikh Dynamic Asset Allocation Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152468 | Parag Parikh Dynamic Asset Allocation Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154154 | Parag Parikh Large Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154155 | Parag Parikh Large Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
