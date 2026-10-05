# Invesco Mutual Fund — data audit

Checked 2026-10-03T04:07:44.530723Z. Counts include plan and option variants.

| Data | Before | After |
|---|---:|---:|
| active | 113 | 92 |
| nav present | 113 | 92 |
| nav recent | 112 | 91 |
| portfolio present | 43 | 90 |
| portfolio valid | 41 | 90 |
| ter present | 90 | 92 |
| scored | 34 | 34 |

## Sync results

```json
{
  "metadata_corrected": 0,
  "nav_rechecks": [
    {
      "code": "147885",
      "observations": 674,
      "source_end": "2025-04-22"
    }
  ],
  "portfolios": {
    "scope": "all",
    "months": 12,
    "sources_checked": 1,
    "sources_discovered": 1,
    "documents": 525,
    "funds_loaded": 111,
    "unmatched": 5,
    "errors": 0,
    "market_caps": 5427
  },
  "ter": {
    "month": "10-2026",
    "eligible": 113,
    "loaded": 113,
    "missing": 0
  },
  "scores": {
    "version": "fund-universe-1.0-category-reference",
    "as_of": "2026-10-02",
    "candidates": 92,
    "scored": 34
  },
  "factsheets": {
    "funds": 109,
    "as_of": "2026-07-31",
    "source": "https://www.invescomutualfund.com/docs/default-source/new-15/invesco-mf-factsheet-july-2026.pdf"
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
| 104636 | Invesco India ELSS Tax Saver Fund | Official scheme benchmark return series not verified |  |
| 104726 | Invesco India Ultra Short to Short Term Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 104728 | Invesco India Ultra Short to Short Term Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 105185 | Invesco India Short Term Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 105189 | Invesco India Short Term Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 105460 | Invesco India Contra Fund | Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 105503 | Invesco India Mid Cap Fund | Official scheme benchmark return series not verified |  |
| 105603 | Invesco India Arbitrage Fund | Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 106144 | Invesco India Large & Mid Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 106177 | Invesco India Corporate Bond Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 106317 | Invesco India Balanced Advantage Fund | Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 106654 | Invesco India Infrastructure Fund | Official scheme benchmark return series not verified |  |
| 107353 | Invesco India Multi Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 107477 | Invesco India Gilt Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 108378 | Invesco India Financial Services Fund | Official scheme benchmark return series not verified |  |
| 112098 | Invesco India Large Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 112120 | Invesco India Money Market Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 112123 | Invesco India Money Market Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 112171 | Invesco India PSU Equity Fund | Official scheme benchmark return series not verified |  |
| 112368 | Invesco India Gold Exchange Traded Fund | Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 114359 | Invesco India Ultra Short Term Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 115284 | Invesco India Nifty 50 Exchange Traded Fund | Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 116077 | Invesco India Gold ETF Fund of Fund | Official scheme benchmark return series not verified; Invalid historical portfolios excluded: 2025-12-31 | Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 118232 | Invesco India Banking and PSU Debt Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 120333 | Invesco India Balanced Advantage Fund | Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 120348 | Invesco India Contra Fund | Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 120357 | Invesco India Large & Mid Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 120385 | Invesco India Financial Services Fund | Official scheme benchmark return series not verified |  |
| 120392 | Invesco India Large Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 120395 | Invesco India PSU Equity Fund | Official scheme benchmark return series not verified |  |
| 120401 | Invesco India Arbitrage Fund | Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 120403 | Invesco India Mid Cap Fund | Official scheme benchmark return series not verified |  |
| 120405 | Invesco India Infrastructure Fund | Official scheme benchmark return series not verified |  |
| 120413 | Invesco India Multi Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 120416 | Invesco India ELSS Tax Saver Fund | Official scheme benchmark return series not verified |  |
| 120444 | Invesco India Banking and PSU Debt Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 120497 | Invesco India Corporate Bond Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 120507 | Invesco India Money Market Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 120520 | Invesco India Gilt Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 120531 | Invesco India Gold ETF Fund of Fund | Official scheme benchmark return series not verified; Invalid historical portfolios excluded: 2025-12-31 | Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 120541 | Invesco India Ultra Short Term Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 120560 | Invesco India Short Term Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 120570 | Invesco India Ultra Short to Short Term Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 126351 | Invesco India - Invesco Pan European Equity Fund of Fund | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 126353 | Invesco India - Invesco Pan European Equity Fund of Fund | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 129187 | Invesco India - Invesco Global Equity Income Fund of Fund | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 129188 | Invesco India - Invesco Global Equity Income Fund of Fund | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 130721 | Invesco India Credit Risk Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 130722 | Invesco India Credit Risk Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 143536 | Invesco India Aggressive Hybrid Fund | Official scheme benchmark return series not verified | Score component not available: allocation_stability |
| 143537 | Invesco India Aggressive Hybrid Fund | Official scheme benchmark return series not verified | Score component not available: allocation_stability |
| 145137 | Invesco India Small Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 145139 | Invesco India Small Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 146456 | Invesco India Equity Savings Fund | Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 146457 | Invesco India Equity Savings Fund | Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 147885 | Invesco India Overnight Fund | Source NAV is stale; verify whether option still publishes NAV; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148481 | Invesco India Focused Fund | Official scheme benchmark return series not verified |  |
| 148483 | Invesco India Focused Fund | Official scheme benchmark return series not verified |  |
| 148613 | Invesco India - Invesco Global Consumer Trends Fund of Fund | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 148614 | Invesco India - Invesco Global Consumer Trends Fund of Fund | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 148751 | Invesco India ESG Integration Strategy Fund | Official scheme benchmark return series not verified |  |
| 148753 | Invesco India ESG Integration Strategy Fund | Official scheme benchmark return series not verified |  |
| 149011 | Invesco India Medium Term Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 149012 | Invesco India Medium Term Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 149763 | Invesco India Flexi Cap Fund | Official scheme benchmark return series not verified |  |
| 149766 | Invesco India Flexi Cap Fund | Official scheme benchmark return series not verified |  |
| 149960 | Invesco India - Invesco EQQQ Nasdaq-100 ETF Fund of Fund | Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 149961 | Invesco India - Invesco EQQQ Nasdaq-100 ETF Fund of Fund | Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 151590 | Invesco India Nifty G-sec Jul 2027 Index Fund | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151593 | Invesco India Nifty G-sec Jul 2027 Index Fund | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151594 | Invesco India Nifty G-sec Sep 2032 Index Fund | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151597 | Invesco India Nifty G-sec Sep 2032 Index Fund | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 152756 | Invesco India Manufacturing Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152758 | Invesco India Manufacturing Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152862 | Invesco India Technology Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152863 | Invesco India Technology Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153046 | Invesco India Multi Asset Allocation Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153047 | Invesco India Multi Asset Allocation Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153288 | Invesco India Business Cycle Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153291 | Invesco India Business Cycle Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153695 | Invesco India Income Plus Arbitrage Active Fund of Fund | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 153697 | Invesco India Income Plus Arbitrage Active Fund of Fund | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 153900 | Invesco India Consumption Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153902 | Invesco India Consumption Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154340 | Invesco India BSE Sensex Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154342 | Invesco India BSE Sensex Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154343 | Invesco India Nifty Bank Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154344 | Invesco India Nifty Bank Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154536 | Invesco India Nifty Bank ETF | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154537 | Invesco India BSE Sensex ETF | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154545 | Invesco India Pharma and Healthcare Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154547 | Invesco India Pharma and Healthcare Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
