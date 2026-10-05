# Shriram Mutual Fund — data audit

Checked 2026-10-03T20:10:20.728491Z. Counts include plan and option variants.

| Data | Before | After |
|---|---:|---:|
| active | 18 | 18 |
| nav present | 18 | 18 |
| nav recent | 18 | 18 |
| portfolio present | 14 | 14 |
| portfolio valid | 14 | 14 |
| ter present | 18 | 18 |
| scored | 8 | 8 |

## Sync results

```json
{
  "metadata_corrected": 0,
  "nav_deferred": [],
  "portfolios": {
    "scope": "all",
    "months": 2,
    "sources_checked": 1,
    "sources_discovered": 1,
    "documents": 10,
    "funds_loaded": 14,
    "unmatched": 4,
    "errors": 1,
    "market_caps": 5427
  },
  "ter": {
    "month": "10-2026",
    "requested_months": [
      "10-2026",
      "09-2026"
    ],
    "eligible": 18,
    "loaded": 18,
    "missing": 0
  },
  "factsheets": {
    "status": "adapter_required"
  },
  "scores": {
    "version": "fund-universe-1.0-category-reference",
    "as_of": "2026-10-02",
    "candidates": 18,
    "scored": 8
  }
}
```

## Outstanding source and calculation gaps

- portfolios: 1 source errors (see portfolio source job)
- Category references remain provisional; official scheme benchmark verification is not inferred from data presence.
- Debt credit quality, duration and liquidity; passive AUM/liquidity; hybrid allocation stability still have unimplemented score components.
- Short inception histories and small peer groups cannot be fixed by fabricating observations.
- IDCW requires distributions for total-return scoring.
- Holdings HHI is per security; consolidated issuer groups still require issuer identity data.

Full per-fund evidence, source URLs, dates and score reasons are in `audit.json`.

| Code | Fund | Data gaps | Score reasons |
|---|---|---|---|
| 125711 | Shriram Aggressive Hybrid Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability |
| 125713 | Shriram Aggressive Hybrid Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability |
| 144902 | Shriram Flexi Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 144905 | Shriram Flexi Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 145819 | Shriram ELSS Tax Saver Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 145820 | Shriram ELSS Tax Saver Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 147405 | Shriram Balanced Advantage Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 147406 | Shriram Balanced Advantage Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 152051 | Shriram Multi Asset Allocation Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152052 | Shriram Multi Asset Allocation Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153076 | Shriram Multi Sector Rotation Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153077 | Shriram Multi Sector Rotation Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154143 | Shriram Money Market Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 154144 | Shriram Money Market Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 154724 | Shriram Gold ETF Passive FOF | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154726 | Shriram Gold ETF Passive FOF | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154727 | Shriram Gold ETF Passive FOF | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154728 | Shriram Gold ETF Passive FOF | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
