# Tata Mutual Fund — data audit

Checked 2026-10-14T18:09:37.990592Z. Counts include plan and option variants.

| Data | Before | After |
|---|---:|---:|
| active | 165 | 165 |
| nav present | 165 | 165 |
| nav recent | 141 | 141 |
| portfolio present | 141 | 141 |
| portfolio valid | 141 | 141 |
| factsheet present | 0 | 0 |
| ter present | 136 | 136 |
| scored | 52 | 52 |

## Sync results

```json
{
  "metadata_corrected": 0,
  "nav_deferred": [
    "119127",
    "119876",
    "119960",
    "147864",
    "147867",
    "150692",
    "150694",
    "152493",
    "152494",
    "152495",
    "152496",
    "152497",
    "152498",
    "153163",
    "153164",
    "153165",
    "153166",
    "100418",
    "101605"
  ],
  "nav_rechecks": [
    {
      "code": "101703",
      "observations": 237,
      "source_end": "2022-09-23"
    },
    {
      "code": "101906",
      "observations": 1080,
      "source_end": "2026-02-20"
    },
    {
      "code": "101909",
      "observations": 237,
      "source_end": "2022-09-23"
    },
    {
      "code": "119097",
      "observations": 237,
      "source_end": "2022-09-23"
    },
    {
      "code": "119126",
      "observations": 237,
      "source_end": "2022-09-23"
    }
  ],
  "portfolios": {
    "scope": "all",
    "months": 2,
    "sources_checked": 1,
    "sources_discovered": 1,
    "documents": 2,
    "funds_loaded": 137,
    "unmatched": 2,
    "errors": 0,
    "market_caps": 5427
  },
  "ter": {
    "month": "10-2026",
    "requested_months": [
      "10-2026",
      "09-2026"
    ],
    "eligible": 146,
    "loaded": 136,
    "missing": 10
  },
  "factsheets": {
    "status": "adapter_required"
  },
  "scores": {
    "version": "fund-universe-1.0-category-reference",
    "as_of": "2026-10-14",
    "candidates": 128,
    "scored": 52
  }
}
```

## Outstanding source and calculation gaps

- NAV source checks queued: 19 records; daily retry rotates oldest checked first
- Category references remain provisional; official scheme benchmark verification is not inferred from data presence.
- Debt credit quality, duration and liquidity; passive AUM/liquidity; hybrid allocation stability still have unimplemented score components.
- Short inception histories and small peer groups cannot be fixed by fabricating observations.
- IDCW requires distributions for total-return scoring.
- Holdings HHI is per security; consolidated issuer groups still require issuer identity data.

Full per-fund evidence, source URLs, dates and score reasons are in `audit.json`.

| Code | Fund | Data gaps | Score reasons |
|---|---|---|---|
| 100414 | Tata Aggressive Hybrid Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability |
| 100415 | Tata Ethical Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 100418 | Tata Income Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 100475 | Tata Large Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 101042 | Tata Gilt Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 101491 | Tata Childrens Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 101548 | Tata Short Term Fund | Portfolio older than 60 days; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 101605 | Tata Medium Term Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 101659 | Tata Nifty 50 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 101672 | Tata Value Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 101703 | Tata Medium Term Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 101714 | Tata Liquid Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 101746 | Tata BSE Sensex Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 101766 | Tata Infrastructure Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 101824 | Tata Large & Mid Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 101847 | Tata Money Market Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 101906 | Tata Equity Savings Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio older than 60 days; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 101909 | Tata Dynamic Bond Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 102328 | Tata Mid Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 102672 | Tata Liquid Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 103159 | Tata Ultra Short to Short Term Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 115942 | Tata Retirement Savings Fund-Progressive Plan | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 115943 | Tata Retirement Savings Fund-Moderate Plan | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 115944 | Tata Retirement Savings Fund-Conservative Plan | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 119053 | Tata Aggressive Hybrid Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability |
| 119097 | Tata Dynamic Bond Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 119126 | Tata Medium Term Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 119127 | Tata Medium Term Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 119160 | Tata Large Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 119172 | Tata Ethical Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 119178 | Tata Mid Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 119202 | Tata Large & Mid Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 119231 | Tata Value Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 119243 | Tata Infrastructure Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 119251 | Tata Retirement Savings Fund-Progressive Plan | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 119255 | Tata Retirement Savings Fund-Moderate Plan | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 119256 | Tata Retirement Savings Fund-Conservative Plan | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 119287 | Tata BSE Sensex Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 119288 | Tata Nifty 50 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 119312 | Tata Childrens Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 119424 | Tata Money Market Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 119861 | Tata Liquid Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 119862 | Tata Liquid Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 119863 | Tata Ultra Short to Short Term Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 119876 | Tata Income Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 119949 | Tata Short Term Fund | Portfolio older than 60 days; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 119953 | Tata Gilt Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 119960 | Tata Equity Savings Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio older than 60 days; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 132756 | Tata ELSS - Tax Saver Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 132757 | Tata ELSS - Tax Saver Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 135793 | Tata Banking & Financial Services Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 135794 | Tata Banking & Financial Services Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 135797 | Tata Digital India Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 135800 | Tata Digital India Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 135804 | Tata India Consumer Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 135805 | Tata India Consumer Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 135810 | Tata India Pharma & Healthcare Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 135812 | Tata India Pharma & Healthcare Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 135813 | Tata Resources & Energy Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 135815 | Tata Resources & Energy Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 144546 | Tata Flexi Cap Fund | Portfolio older than 60 days; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 144548 | Tata Flexi Cap Fund | Portfolio older than 60 days; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 145206 | Tata Small Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 145208 | Tata Small Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 145723 | Tata Arbitrage Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability |
| 145724 | Tata Arbitrage Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability |
| 145801 | Tata Nifty 50 Exchange Traded Fund | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146007 | Tata Balanced Advantage Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; Invalid historical portfolios excluded: 2026-02-28, 2026-03-31, 2026-05-31, 2026-06-30, 2026-07-31 | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 146010 | Tata Balanced Advantage Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; Invalid historical portfolios excluded: 2026-02-28, 2026-03-31, 2026-05-31, 2026-06-30, 2026-07-31 | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 146070 | Tata Ultra Short Term Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 146075 | Tata Ultra Short Term Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 146977 | Tata Overnight Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 146978 | Tata Overnight Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146979 | Tata Overnight Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146980 | Tata Overnight Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 147614 | Tata Nifty Private Bank Exchange Traded Fund | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147757 | Tata Focused Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 147760 | Tata Focused Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 147864 | Tata Quant Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 147867 | Tata Quant Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 148050 | Tata Multi Asset Allocation Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 148053 | Tata Multi Asset Allocation Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 148947 | Tata Dividend Yield Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 148948 | Tata Dividend Yield Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 149003 | Tata Floating Interest Rates Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 149007 | Tata Floating Interest Rates Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 149068 | Tata Business Cycle Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 149071 | Tata Business Cycle Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 149351 | Tata Corporate Bond Fund | Portfolio older than 60 days; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 149361 | Tata Corporate Bond Fund | Portfolio older than 60 days; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 149959 | Tata Nifty India Digital Exchange Traded Fund | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 150326 | Tata Nifty SDL Plus AAA PSU Bond Dec 2027 60 40 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 150330 | Tata Nifty SDL Plus AAA PSU Bond Dec 2027 60 40 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 150344 | Tata Nifty India Digital ETF Fund of Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 150345 | Tata Nifty India Digital ETF Fund of Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 150532 | TATA HOUSING OPPORTUNITIES FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 150537 | TATA HOUSING OPPORTUNITIES FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 150692 | TATA CRISIL-IBX GILT INDEX - APRIL 2026 INDEX FUND | Source NAV is stale; verify whether option still publishes NAV; Portfolio older than 60 days; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 150694 | TATA CRISIL-IBX GILT INDEX - APRIL 2026 INDEX FUND | Source NAV is stale; verify whether option still publishes NAV; Portfolio older than 60 days; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 150738 | Tata Nifty Midcap 150 Momentum 50 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 150741 | Tata Nifty Midcap 150 Momentum 50 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151232 | TATA MULTICAP FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 151235 | TATA MULTICAP FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 151273 | Tata Nifty G-Sec Dec 2029 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151275 | Tata Nifty G-Sec Dec 2029 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151301 | Tata Nifty G-Sec Dec 2026 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151306 | Tata Nifty G-Sec Dec 2026 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 152284 | Tata Gold Exchange Traded Fund | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 152285 | Tata Silver Exchange Traded Fund | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 152287 | Tata Gold ETF Fund of Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152290 | Tata Gold ETF Fund of Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152293 | Tata Silver ETF Fund of Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152297 | Tata Silver ETF Fund of Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152493 | Tata Fixed Maturity Plan Series 61 Scheme A (91 days) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 152494 | Tata Fixed Maturity Plan Series 61 Scheme A (91 days) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 152495 | Tata Fixed Maturity Plan Series 61 Scheme A (91 days) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 152496 | Tata Fixed Maturity Plan Series 61 Scheme A (91 days) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 152497 | Tata Fixed Maturity Plan Series 61 Scheme A (91 days) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 152498 | Tata Fixed Maturity Plan Series 61 Scheme A (91 days) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 152557 | Tata Nifty Auto Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152560 | Tata Nifty Auto Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152564 | Tata Nifty MidSmall Healthcare Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152567 | Tata Nifty MidSmall Healthcare Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152570 | Tata Nifty Realty Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152573 | Tata Nifty Realty Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152574 | Tata Nifty Financial Services Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152577 | Tata Nifty Financial Services Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152588 | Tata Nifty500 Multicap India Manufacturing 50:30:20 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152590 | Tata Nifty500 Multicap India Manufacturing 50:30:20 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152595 | Tata Nifty500 Multicap Infrastructure 50:30:20 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152596 | Tata Nifty500 Multicap Infrastructure 50:30:20 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152742 | Tata Nifty India Tourism Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152746 | Tata Nifty India Tourism Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152834 | Tata Nifty200 Alpha 30 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152836 | Tata Nifty200 Alpha 30 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152951 | Tata Nifty Capital Markets Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152954 | Tata Nifty Capital Markets Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153055 | Tata India Innovation Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153059 | Tata India Innovation Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153132 | Tata BSE Select Business Groups Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153134 | Tata BSE Select Business Groups Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153163 | Tata Fixed Maturity Plan Series 61 Scheme D (91 Days) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 153164 | Tata Fixed Maturity Plan Series 61 Scheme D (91 Days) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 153165 | Tata Fixed Maturity Plan Series 61 Scheme D (91 Days) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 153166 | Tata Fixed Maturity Plan Series 61 Scheme D (91 Days) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 153420 | Tata BSE Quality Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153425 | Tata BSE Quality Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153511 | Tata Income Plus Arbitrage Active FOF | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 153513 | Tata Income Plus Arbitrage Active FOF | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 153580 | Tata Nifty Midcap 150 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153581 | Tata Nifty Midcap 150 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153688 | Tata Liquid Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 153689 | Tata Liquid Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 153855 | Tata Nifty Next 50 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153858 | Tata Nifty Next 50 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154064 | Tata BSE Multicap Consumption 50:30:20 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154066 | Tata BSE Multicap Consumption 50:30:20 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154405 | Tata Multi Sector Passive FOF | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 154409 | Tata Multi Sector Passive FOF | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 154744 | Tata CRISIL-IBX Financial Services 3-6 Months Debt Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154745 | Tata CRISIL-IBX Financial Services 3-6 Months Debt Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154746 | Tata CRISIL-IBX Financial Services 3-6 Months Debt Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154747 | Tata CRISIL-IBX Financial Services 3-6 Months Debt Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154748 | Tata CRISIL-IBX Financial Services 3-6 Months Debt Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154749 | Tata CRISIL-IBX Financial Services 3-6 Months Debt Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
