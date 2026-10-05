# Canara Robeco Mutual Fund — data audit

Checked 2026-10-03T04:07:33.285903Z. Counts include plan and option variants.

| Data | Before | After |
|---|---:|---:|
| active | 50 | 50 |
| nav present | 50 | 50 |
| nav recent | 50 | 50 |
| portfolio present | 0 | 26 |
| portfolio valid | 0 | 26 |
| ter present | 50 | 50 |
| scored | 26 | 26 |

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
    "documents": 57,
    "funds_loaded": 26,
    "unmatched": 0,
    "errors": 0,
    "market_caps": 5427
  },
  "ter": {
    "month": "10-2026",
    "requested_months": [
      "10-2026",
      "09-2026"
    ],
    "eligible": 50,
    "loaded": 50,
    "missing": 0
  },
  "factsheets": {
    "status": "loaded_with_equity_portfolios"
  },
  "scores": {
    "version": "fund-universe-1.0-category-reference",
    "as_of": "2026-10-02",
    "candidates": 50,
    "scored": 26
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
| 100597 | Canara Robeco Gilt Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 100601 | Canara Robeco Conservative Hybrid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 101588 | Canara Robeco Medium To Long Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 101922 | Canara Robeco Flexi Cap Fund | Official scheme benchmark return series not verified |  |
| 102913 | Canara Robeco Ultra Short to Short Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 102920 | Canara Robeco Large and Mid Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 103390 | Canara Robeco Infrastructure Fund | Official scheme benchmark return series not verified |  |
| 106166 | Canara Robeco Aggressive Hybrid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 109371 | Canara Robeco Ultra Short Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 111722 | Canara Robeco ELSS - Tax Saver Fund | Official scheme benchmark return series not verified |  |
| 111962 | Canara Robeco Dynamic Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 112152 | Canara Robeco Consumption Fund | Official scheme benchmark return series not verified |  |
| 113221 | Canara Robeco Large Cap Fund | Official scheme benchmark return series not verified |  |
| 115077 | Canara Robeco Short Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 118267 | Canara Robeco Infrastructure Fund | Official scheme benchmark return series not verified |  |
| 118269 | Canara Robeco Large Cap Fund | Official scheme benchmark return series not verified |  |
| 118272 | Canara Robeco Aggressive Hybrid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 118273 | Canara Robeco Consumption Fund | Official scheme benchmark return series not verified |  |
| 118275 | Canara Robeco Flexi Cap Fund | Official scheme benchmark return series not verified |  |
| 118278 | Canara Robeco Large and Mid Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 118282 | Canara Robeco Medium To Long Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 118284 | Canara Robeco Dynamic Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 118285 | Canara Robeco ELSS - Tax Saver Fund | Official scheme benchmark return series not verified |  |
| 118291 | Canara Robeco Ultra Short to Short Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 118299 | Canara Robeco Gilt Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 118309 | Canara Robeco Conservative Hybrid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 118317 | Canara Robeco Ultra Short Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 118320 | Canara Robeco Short Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 126685 | Canara Robeco Corporate Bond Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 126687 | Canara Robeco Corporate Bond Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 146127 | Canara Robeco Small Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 146130 | Canara Robeco Small Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 148883 | Canara Robeco Focused Fund | Official scheme benchmark return series not verified |  |
| 148884 | Canara Robeco Focused Fund | Official scheme benchmark return series not verified |  |
| 149085 | Canara Robeco Value Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149088 | Canara Robeco Value Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 150503 | Canara Robeco Banking and PSU Debt Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 150505 | Canara Robeco Banking and PSU Debt Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 150816 | Canara Robeco Mid Cap Fund | Official scheme benchmark return series not verified |  |
| 150817 | Canara Robeco Mid Cap Fund | Official scheme benchmark return series not verified |  |
| 151821 | Canara Robeco Multi Cap Fund | Official scheme benchmark return series not verified |  |
| 151824 | Canara Robeco Multi Cap Fund | Official scheme benchmark return series not verified |  |
| 152447 | Canara Robeco Manufacturing Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152450 | Canara Robeco Manufacturing Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152688 | Canara Robeco Balanced Advantage Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152690 | Canara Robeco Balanced Advantage Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153465 | Canara Robeco Multi Asset Allocation Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153466 | Canara Robeco Multi Asset Allocation Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154248 | Canara Robeco Banking and Financial Services Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154250 | Canara Robeco Banking and Financial Services Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
