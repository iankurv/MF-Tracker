# 360 ONE Mutual Fund — data audit

Checked 2026-10-03T04:07:28.497715Z. Counts include plan and option variants.

| Data | Before | After |
|---|---:|---:|
| active | 28 | 18 |
| nav present | 28 | 18 |
| nav recent | 28 | 18 |
| portfolio present | 8 | 18 |
| portfolio valid | 0 | 18 |
| ter present | 22 | 18 |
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
    "documents": 12,
    "funds_loaded": 28,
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
    "eligible": 28,
    "loaded": 28,
    "missing": 0
  },
  "factsheets": {
    "funds": 28,
    "source": "https://s3.ap-south-1.amazonaws.com/x-web-s3.360.one/360_ONE_MF_August_2026_faff336220.pdf",
    "as_of": "2026-08-31",
    "unmatched": []
  },
  "scores": {
    "version": "fund-universe-1.0-category-reference",
    "as_of": "2026-10-02",
    "candidates": 22,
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
| 122612 | 360 ONE Dynamic Term Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 122711 | 360 ONE Dynamic Term Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 122715 | 360 ONE Dynamic Term Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 131578 | 360 ONE Focused Fund | Official scheme benchmark return series not verified |  |
| 131580 | 360 ONE Focused Fund | Official scheme benchmark return series not verified |  |
| 149317 | 360 ONE QUANT FUND | Official scheme benchmark return series not verified |  |
| 149318 | 360 ONE QUANT FUND | Official scheme benchmark return series not verified |  |
| 151164 | 360 ONE ELSS Tax Saver Nifty 50 Index Fund | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151165 | 360 ONE ELSS Tax Saver Nifty 50 Index Fund | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151796 | 360 ONE Flexicap Fund | Official scheme benchmark return series not verified |  |
| 151799 | 360 ONE Flexicap Fund | Official scheme benchmark return series not verified |  |
| 152075 | 360 ONE Balanced Hybrid Fund | Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152076 | 360 ONE Balanced Hybrid Fund | Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153357 | 360 ONE Gold ETF | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153415 | 360 ONE Silver ETF | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153772 | 360 ONE Multi Asset Allocation Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153774 | 360 ONE Multi Asset Allocation Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154366 | 360 ONE MSCI India ETF | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
