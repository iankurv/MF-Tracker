# Bandhan Mutual Fund — data audit

Checked 2026-10-03T04:07:32.068815Z. Counts include plan and option variants.

| Data | Before | After |
|---|---:|---:|
| active | 191 | 167 |
| nav present | 190 | 166 |
| nav recent | 179 | 155 |
| portfolio present | 36 | 160 |
| portfolio valid | 34 | 160 |
| ter present | 134 | 155 |
| scored | 54 | 56 |

## Sync results

```json
{
  "metadata_corrected": 2,
  "nav_rechecks": [
    {
      "code": "146081",
      "observations": 143,
      "source_end": "2022-04-26"
    },
    {
      "code": "146082",
      "observations": 143,
      "source_end": "2022-04-26"
    },
    {
      "code": "146087",
      "observations": 143,
      "source_end": "2022-04-26"
    },
    {
      "code": "150744",
      "observations": 858,
      "source_end": "2026-04-30"
    },
    {
      "code": "150746",
      "observations": 858,
      "source_end": "2026-04-30"
    },
    {
      "code": "153316",
      "observations": 58,
      "source_end": "2025-05-15"
    },
    {
      "code": "153317",
      "observations": 58,
      "source_end": "2025-05-15"
    },
    {
      "code": "153318",
      "observations": 58,
      "source_end": "2025-05-15"
    },
    {
      "code": "153319",
      "observations": 58,
      "source_end": "2025-05-15"
    },
    {
      "code": "153389",
      "observations": 371,
      "source_end": "2026-09-11"
    },
    {
      "code": "153391",
      "observations": 371,
      "source_end": "2026-09-11"
    }
  ],
  "portfolios": {
    "scope": "all",
    "months": 12,
    "sources_checked": 1,
    "sources_discovered": 1,
    "documents": 77,
    "funds_loaded": 156,
    "unmatched": 14,
    "errors": 0,
    "market_caps": 5427
  },
  "ter": {
    "month": "10-2026",
    "eligible": 179,
    "loaded": 0,
    "missing": 179
  },
  "scores": {
    "version": "fund-universe-1.0-category-reference",
    "as_of": "2026-10-02",
    "candidates": 138,
    "scored": 54
  },
  "portfolio_repair": {
    "archived_workbooks": 919,
    "source": "Official monthly workbooks; last 12 published months retained",
    "parser_fixes": [
      "ETF/FOF titles",
      "Officially disclosed fund renames",
      "Futures notionals separated from NAV assets",
      "Net current assets components not double counted"
    ]
  },
  "nav_unavailable": [
    {
      "code": "108694",
      "reason": "Provider returns no historical NAVs in requested five-year window"
    }
  ]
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
| 108545 | Bandhan Income Plus Arbitrage Active FOF | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 108557 | Bandhan Gilt    Fund | Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 108558 | Bandhan Gilt Fund | Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 108559 | Bandhan Gilt  Fund | Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 108561 | BANDHAN Dynamic Term   Fund | Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 108592 | Bandhan Focused Fund | Official scheme benchmark return series not verified |  |
| 108594 | BANDHAN Flexi Cap Fund | Official scheme benchmark return series not verified |  |
| 108596 | Bandhan Large & Mid Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 108632 | BANDHAN ULTRA SHORT TO SHORT TERM FUND | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 108646 | Bandhan    10 year Constant Maturity Gilt Fund | Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 108650 | Bandhan Money Market   Fund | Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 108675 | BANDHAN Dynamic Term  Fund | Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 108694 | BANDHAN LIQUID Fund | NAV history missing; TER not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 108728 | Bandhan Medium Term Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 108753 | Bandhan   10 year Constant Maturity Gilt Fund | Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 108756 | Bandhan Money Market  Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 108757 | Bandhan Money Market Fund | Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 108765 | Bandhan Medium to Long Term Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 108768 | Bandhan Medium to Long Term Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 108799 | BANDHAN LARGE CAP FUND | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 108845 | BANDHAN Arbitrage Fund | Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 108909 | Bandhan Value Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 108995 | BANDHAN EQUITY SAVINGS FUND | Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 111343 | Bandhan 10  year Constant Maturity Gilt Fund | Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 111524 | BANDHAN Dynamic Term Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 111525 | Bandhan Gilt   Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 111569 | BANDHAN ELSS - Tax Saver Fund | Official scheme benchmark return series not verified |  |
| 112327 | Bandhan Conservative Hybrid Passive FOF | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 112329 | Bandhan Multi-Asset Passive FOF | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 112332 | Bandhan Aggressive Hybrid Passive FOF | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 112353 | BANDHAN CONSERVATIVE HYBRID FUND | Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 112877 | BANDHAN Nifty 50 Index Fund | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 114476 | BANDHAN Infrastructure Fund | Official scheme benchmark return series not verified |  |
| 118371 | BANDHAN ULTRA SHORT TO SHORT TERM FUND | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 118384 | Bandhan Money  Market Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 118387 | Bandhan 10 year Constant Maturity Gilt Fund | Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 118394 | Bandhan Medium to Long Term Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 118401 | Bandhan Medium Term Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 118407 | Bandhan Short Term Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 118410 | Bandhan Income Plus Arbitrage Active FOF | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 118416 | BANDHAN Dynamic Term Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 118419 | Bandhan Large & Mid Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 118421 | Bandhan Focused Fund | Official scheme benchmark return series not verified |  |
| 118424 | BANDHAN Flexi Cap Fund | Official scheme benchmark return series not verified |  |
| 118464 | Bandhan Gilt   Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 118469 | BANDHAN Infrastructure Fund | Official scheme benchmark return series not verified |  |
| 118473 | BANDHAN ELSS - Tax Saver Fund | Official scheme benchmark return series not verified |  |
| 118474 | BANDHAN Arbitrage Fund | Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 118477 | BANDHAN EQUITY SAVINGS FUND | Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 118479 | BANDHAN LARGE CAP FUND | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 118481 | Bandhan Value Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 118482 | BANDHAN Nifty 50 Index Fund | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 118485 | Bandhan Aggressive Hybrid Passive FOF | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 118486 | Bandhan Conservative Hybrid Passive FOF | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 118489 | Bandhan Multi-Asset Passive FOF | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 118491 | BANDHAN CONSERVATIVE HYBRID FUND | Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 121279 | Bandhan Banking and PSU Debt Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 121280 | Bandhan Banking and PSU Debt Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 131355 | BANDHAN Balanced Advantage Fund | Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 131357 | BANDHAN Balanced Advantage Fund | Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 135914 | BANDHAN Corporate Bond Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 135916 | BANDHAN Corporate Bond Fund | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 139839 | BANDHAN Nifty 50 ETF | Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 139840 | BANDHAN BSE Sensex ETF | Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 140381 | Bandhan Aggressive Hybrid Fund | Official scheme benchmark return series not verified | Score component not available: allocation_stability |
| 140382 | Bandhan Aggressive Hybrid Fund | Official scheme benchmark return series not verified | Score component not available: allocation_stability |
| 140603 | BANDHAN CREDIT RISK FUND | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 140609 | BANDHAN CREDIT RISK FUND | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 144171 | BANDHAN ULTRA SHORT TERM FUND | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 144173 | BANDHAN ULTRA SHORT TERM FUND | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 146081 | IDFC FIXED TERM PLAN SERIES - 167 (1202 DAYS) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146082 | IDFC FIXED TERM PLAN SERIES - 167 (1202 DAYS) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146087 | IDFC FIXED TERM PLAN SERIES - 167 (1202 DAYS) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146695 | BANDHAN FIXED TERM PLAN SERIES - 179 (3652 DAYS) | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 146701 | BANDHAN FIXED TERM PLAN SERIES - 179 (3652 DAYS) | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 147944 | BANDHAN Small Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 147946 | BANDHAN Small Cap Fund | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 148705 | BANDHAN FLOATING INTEREST RATES FUND | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 148711 | BANDHAN FLOATING INTEREST RATES FUND | Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 148786 | BANDHAN CRISIL IBX GILT JUNE 2027 INDEX FUND | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 148789 | BANDHAN CRISIL IBX GILT JUNE 2027 INDEX FUND | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 148790 | BANDHAN CRISIL IBX GILT APRIL 2028 INDEX FUND | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 148792 | BANDHAN CRISIL IBX GILT APRIL 2028 INDEX FUND | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 149098 | Bandhan US specific Equity Active FOF | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 149100 | Bandhan US specific Equity Active FOF | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 149303 | BANDHAN MULTI CAP FUND | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149305 | BANDHAN MULTI CAP FUND | Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149832 | BANDHAN NIFTY 100 INDEX FUND | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 149833 | BANDHAN NIFTY 100 INDEX FUND | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 150402 | BANDHAN MID CAP FUND | Official scheme benchmark return series not verified |  |
| 150404 | BANDHAN MID CAP FUND | Official scheme benchmark return series not verified |  |
| 150591 | BANDHAN NIFTY200 MOMENTUM 30 INDEX FUND | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 150592 | BANDHAN NIFTY200 MOMENTUM 30 INDEX FUND | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 150633 | BANDHAN Nifty100 Low Volatility 30 Index Fund | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 150636 | BANDHAN Nifty100 Low Volatility 30 Index Fund | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 150716 | BANDHAN TRANSPORTATION AND LOGISTICS FUND | Official scheme benchmark return series not verified |  |
| 150717 | BANDHAN TRANSPORTATION AND LOGISTICS FUND | Official scheme benchmark return series not verified |  |
| 150744 | BANDHAN CRISIL IBX GILT APRIL 2026 INDEX FUND | Source NAV is stale; verify whether option still publishes NAV; Portfolio older than 60 days; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: cost; Score component not available: aum_liquidity |
| 150746 | BANDHAN CRISIL IBX GILT APRIL 2026 INDEX FUND | Source NAV is stale; verify whether option still publishes NAV; Portfolio older than 60 days; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: cost; Score component not available: aum_liquidity |
| 150868 | BANDHAN CRISIL IBX 90:10 SDL PLUS GILT - NOV 2026 INDEX FUND | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 150869 | BANDHAN CRISIL IBX 90:10 SDL PLUS GILT - NOV 2026 INDEX FUND | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 150871 | BANDHAN CRISIL IBX 90:10 SDL PLUS GILT - APRIL 2032 INDEX FUND | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 150873 | BANDHAN CRISIL IBX 90:10 SDL PLUS GILT - APRIL 2032 INDEX FUND | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 150888 | BANDHAN CRISIL IBX 90:10 SDL PLUS GILT - SEPTEMBER 2027 INDEX FUND | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 150890 | BANDHAN CRISIL IBX 90:10 SDL PLUS GILT - SEPTEMBER 2027 INDEX FUND | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151408 | BANDHAN CRISIL IBX GILT APRIL 2032 INDEX FUND | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151409 | BANDHAN CRISIL IBX GILT APRIL 2032 INDEX FUND | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151546 | Bandhan US Treasury Bond 0-1 year specific Debt Passive FOF | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 151548 | Bandhan US Treasury Bond 0-1 year specific Debt Passive FOF | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 151816 | BANDHAN FINANCIAL SERVICES FUND | Official scheme benchmark return series not verified |  |
| 151818 | BANDHAN FINANCIAL SERVICES FUND | Official scheme benchmark return series not verified |  |
| 152041 | Bandhan Nifty IT Index Fund | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 152043 | Bandhan Nifty IT Index Fund | Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 152102 | BANDHAN RETIREMENT FUND | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 152103 | BANDHAN RETIREMENT FUND | Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 152177 | Bandhan Nifty Alpha 50 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152179 | Bandhan Nifty Alpha 50 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152264 | BANDHAN Nifty Smallcap 250 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152266 | BANDHAN Nifty Smallcap 250 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152324 | BANDHAN MULTI ASSET ALLOCATION FUND | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152326 | BANDHAN MULTI ASSET ALLOCATION FUND | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152518 | BANDHAN LONG TERM FUND | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 152520 | BANDHAN LONG TERM FUND | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 152606 | BANDHAN INNOVATION FUND | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152607 | BANDHAN INNOVATION FUND | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152716 | BANDHAN NIFTY TOTAL MARKET INDEX FUND | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152717 | BANDHAN NIFTY TOTAL MARKET INDEX FUND | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152792 | BANDHAN NIFTY BANK INDEX FUND | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152793 | BANDHAN NIFTY BANK INDEX FUND | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152843 | Bandhan BSE Healthcare Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152844 | Bandhan BSE Healthcare Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152855 | Bandhan Nifty Midcap 150 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152856 | Bandhan Nifty Midcap 150 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152877 | Bandhan Business Cycle Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152878 | Bandhan Business Cycle Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152990 | Bandhan Nifty 500 Value 50 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152991 | Bandhan Nifty 500 Value 50 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153002 | Bandhan Nifty 500 Momentum 50 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153003 | Bandhan Nifty 500 Momentum 50 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153113 | Bandhan Nifty 200 Quality 30 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153114 | Bandhan Nifty 200 Quality 30 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153212 | Bandhan Nifty Alpha Low Volatility 30 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153213 | Bandhan Nifty Alpha Low Volatility 30 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153316 | Bandhan Fixed Maturity Plan (FMP) - Series 209 (93 Days) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 153317 | Bandhan Fixed Maturity Plan (FMP) - Series 209 (93 Days) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 153318 | Bandhan Fixed Maturity Plan (FMP) - Series 209 (93 Days) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 153319 | Bandhan Fixed Maturity Plan (FMP) - Series 209 (93 Days) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 153349 | Bandhan Nifty Next 50 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153350 | Bandhan Nifty Next 50 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153389 | Bandhan CRISIL-IBX 10:90 Gilt Plus SDL Index - Dec 2029 Fund | Source NAV is stale; verify whether option still publishes NAV; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153391 | Bandhan CRISIL-IBX 10:90 Gilt Plus SDL Index - Dec 2029 Fund | Source NAV is stale; verify whether option still publishes NAV; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153407 | Bandhan CRISIL-IBX Financial Services 3-6 Months Debt Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153408 | Bandhan CRISIL-IBX Financial Services 3-6 Months Debt Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153721 | Bandhan Multi-Factor Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153722 | Bandhan Multi-Factor Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153838 | Bandhan BSE India Sector Leaders Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153839 | Bandhan BSE India Sector Leaders Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153929 | Bandhan Silver ETF | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153930 | Bandhan Gold ETF | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153972 | Bandhan Healthcare Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153974 | Bandhan Healthcare Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154129 | Bandhan Gold ETF FOF | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154130 | Bandhan Gold ETF FOF | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154135 | Bandhan Silver ETF FOF | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154136 | Bandhan Silver ETF FOF | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154598 | Bandhan Contra Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154600 | Bandhan Contra Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
