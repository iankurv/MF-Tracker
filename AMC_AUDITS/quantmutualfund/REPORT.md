# quant Mutual Fund — data audit

Checked 2026-10-03T04:08:02.229008Z. Counts include plan and option variants.

| Data | Before | After |
|---|---:|---:|
| active | 76 | 60 |
| nav present | 76 | 60 |
| nav recent | 73 | 57 |
| portfolio present | 44 | 57 |
| portfolio valid | 0 | 57 |
| ter present | 60 | 60 |
| scored | 38 | 38 |

## Sync results

```json
{
  "metadata_corrected": 2,
  "nav_deferred": [],
  "nav_rechecks": [
    {
      "code": "148510",
      "observations": 1189,
      "source_end": "2025-12-15"
    },
    {
      "code": "148512",
      "observations": 1189,
      "source_end": "2025-12-15"
    },
    {
      "code": "148513",
      "observations": 1189,
      "source_end": "2025-12-15"
    }
  ],
  "portfolios": {
    "scope": "all",
    "months": 12,
    "sources_checked": 1,
    "sources_discovered": 1,
    "documents": 348,
    "funds_loaded": 73,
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
    "eligible": 76,
    "loaded": 76,
    "missing": 0
  },
  "factsheets": {
    "funds": 73,
    "source": "https://quantmutual.com/Admin/Factsheet/quant_Factsheet_October_2026.pdf",
    "as_of": "2026-09-30",
    "unmatched": []
  },
  "scores": {
    "version": "fund-universe-1.0-category-reference",
    "as_of": "2026-10-02",
    "candidates": 62,
    "scored": 38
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
| 100175 | Quant ELSS Tax Saver Fund | Official scheme benchmark return series not verified |  |
| 100177 | Quant Small Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 100631 | Quant Multi Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 101065 | Quant Mid Cap Fund | Official scheme benchmark return series not verified |  |
| 101070 | Quant Aggressive Hybrid Fund | Official scheme benchmark return series not verified | Score component not available: allocation_stability |
| 101072 | Quant Multi Asset Allocation Fund | Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 104513 | Quant Large & Mid Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 106170 | Quant Infrastructure Fund | Official scheme benchmark return series not verified |  |
| 109275 | Quant Focused Fund | Official scheme benchmark return series not verified |  |
| 109830 | Quant Flexi Cap Fund | Official scheme benchmark return series not verified |  |
| 120819 | Quant Aggressive Hybrid Fund | Official scheme benchmark return series not verified | Score component not available: allocation_stability |
| 120821 | Quant Multi Asset Allocation Fund | Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 120823 | Quant Multi Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 120826 | Quant Large & Mid Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 120828 | Quant Small Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 120833 | Quant Infrastructure Fund | Official scheme benchmark return series not verified |  |
| 120834 | Quant Focused Fund | Official scheme benchmark return series not verified |  |
| 120841 | Quant Mid Cap Fund | Official scheme benchmark return series not verified |  |
| 120843 | Quant Flexi Cap Fund | Official scheme benchmark return series not verified |  |
| 120847 | Quant ELSS Tax Saver Fund | Official scheme benchmark return series not verified |  |
| 148510 | Quant Liquid Fund | Source NAV is stale; verify whether option still publishes NAV; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 148512 | Quant Liquid Fund | Source NAV is stale; verify whether option still publishes NAV; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 148513 | Quant Liquid Fund | Source NAV is stale; verify whether option still publishes NAV; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 148560 | quant ESG Integration Strategy Fund | Official scheme benchmark return series not verified |  |
| 148564 | quant ESG Integration Strategy Fund | Official scheme benchmark return series not verified |  |
| 148923 | quant Quantamental Fund | Official scheme benchmark return series not verified |  |
| 148925 | quant Quantamental Fund | Official scheme benchmark return series not verified |  |
| 149335 | Quant Value Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149337 | Quant Value Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 150440 | quant Large Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 150441 | quant Large Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 151228 | quant Gilt Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 151230 | quant Gilt Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 151713 | quant Dynamic Asset Allocation Fund | Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 151714 | quant Dynamic Asset Allocation Fund | Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 151757 | quant Business Cycle Fund | Official scheme benchmark return series not verified |  |
| 151758 | quant Business Cycle Fund | Official scheme benchmark return series not verified |  |
| 151788 | quant BFSI Fund | Official scheme benchmark return series not verified |  |
| 151791 | quant BFSI Fund | Official scheme benchmark return series not verified |  |
| 151853 | quant Healthcare Fund | Official scheme benchmark return series not verified |  |
| 151855 | quant Healthcare Fund | Official scheme benchmark return series not verified |  |
| 151913 | quant Manufacturing Fund | Official scheme benchmark return series not verified |  |
| 151916 | quant Manufacturing Fund | Official scheme benchmark return series not verified |  |
| 152067 | quant Teck Fund | Official scheme benchmark return series not verified |  |
| 152070 | quant Teck Fund | Official scheme benchmark return series not verified |  |
| 152189 | quant Momentum Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152190 | quant Momentum Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152255 | quant Commodities Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152256 | quant Commodities Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152336 | quant Consumption Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152338 | quant Consumption Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152413 | quant PSU Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152415 | quant PSU Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153426 | quant Arbitrage Fund | Official scheme benchmark return series not verified; Invalid historical portfolios excluded: 2025-09-30 | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153428 | quant Arbitrage Fund | Official scheme benchmark return series not verified; Invalid historical portfolios excluded: 2025-09-30 | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153705 | quant Equity Savings Fund | Official scheme benchmark return series not verified; Invalid historical portfolios excluded: 2026-01-30, 2026-03-31 | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153707 | quant Equity Savings Fund | Official scheme benchmark return series not verified; Invalid historical portfolios excluded: 2026-01-30, 2026-03-31 | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154625 | quant Silver ETF | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154657 | quant Income Plus Arbitrage Active FOF | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 154658 | quant Income Plus Arbitrage Active FOF | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
