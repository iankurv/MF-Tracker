# Axis Mutual Fund — data audit

Checked 2026-10-14T16:45:04.544087Z. Counts include plan and option variants.

| Data | Before | After |
|---|---:|---:|
| active | 191 | 191 |
| nav present | 191 | 191 |
| nav recent | 184 | 184 |
| portfolio present | 0 | 0 |
| portfolio valid | 0 | 0 |
| factsheet present | 187 | 187 |
| ter present | 175 | 175 |
| scored | 54 | 54 |

## Sync results

```json
{
  "metadata_corrected": 0,
  "nav_deferred": [
    "151588",
    "153050"
  ],
  "nav_rechecks": [
    {
      "code": "153051",
      "observations": 444,
      "source_end": "2026-09-11"
    },
    {
      "code": "153172",
      "observations": 430,
      "source_end": "2026-09-11"
    },
    {
      "code": "153174",
      "observations": 430,
      "source_end": "2026-09-11"
    },
    {
      "code": "151586",
      "observations": 815,
      "source_end": "2026-07-30"
    }
  ],
  "nav_unavailable": [
    {
      "code": "128954",
      "reason": "No historical NAVs in requested date range"
    }
  ],
  "portfolios": {
    "scope": "all",
    "months": 2,
    "sources_checked": 1,
    "sources_discovered": 0,
    "documents": 0,
    "funds_loaded": 0,
    "unmatched": 0,
    "errors": 1,
    "market_caps": 5427
  },
  "ter": {
    "month": "10-2026",
    "requested_months": [
      "10-2026",
      "09-2026"
    ],
    "eligible": 177,
    "loaded": 175,
    "missing": 2
  },
  "factsheets": {
    "funds": 187,
    "source": "https://www.axismf.com/efactsheet/Aug-2026/index.html",
    "unmatched": [
      "AXIS SPECIAL SITUATIONS FUND",
      "AXIS CRISIL IBX 70:30 CPSE PLUS SDL AUGUST 2026 INDEX FUND",
      "AXIS CRISIL IBX SDL JUNE 2034 DEBT INDEX FUND",
      "AXIS NIFTY AAA BOND PLUS SDL APR 2026 50:50 ETF",
      "AXIS NIFTY AAA BOND PLUS SDL APR 2026 50:50 ETF FOF"
    ],
    "errors": 0,
    "source_errors": [],
    "holdings_loaded": false
  },
  "scores": {
    "version": "fund-universe-1.0-category-reference",
    "as_of": "2026-10-13",
    "candidates": 128,
    "scored": 54
  }
}
```

## Outstanding source and calculation gaps

- NAV source checks queued: 2 records; daily retry rotates oldest checked first
- portfolios: 1 source errors (see portfolio source job)
- Category references remain provisional; official scheme benchmark verification is not inferred from data presence.
- Debt credit quality, duration and liquidity; passive AUM/liquidity; hybrid allocation stability still have unimplemented score components.
- Short inception histories and small peer groups cannot be fixed by fabricating observations.
- IDCW requires distributions for total-return scoring.
- Holdings HHI is per security; consolidated issuer groups still require issuer identity data.

Full per-fund evidence, source URLs, dates and score reasons are in `audit.json`.

| Code | Fund | Data gaps | Score reasons |
|---|---|---|---|
| 112210 | Axis Liquid Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 112211 | Axis Liquid Fund | Portfolio not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 112212 | Axis Liquid Fund | Portfolio not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 112213 | Axis Liquid Fund | Portfolio not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 112214 | Axis Ultra Short to Short Term Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 112277 | Axis Large Cap Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 112323 | Axis ELSS- Tax Saver Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 112354 | Axis Short Term Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 112712 | Axis Liquid Fund | Portfolio not loaded; TER not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 112713 | Axis Liquid Fund | Portfolio not loaded; TER not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 112714 | Axis Liquid Fund | Portfolio not loaded; TER not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 112715 | Axis Liquid Fund | Portfolio not loaded; TER not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 112717 | Axis Ultra Short to Short Term Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 112721 | Axis Short Term Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 112924 | Axis Conservative Hybrid Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 113064 | Axis Multi Asset Allocation Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 113434 | Axis Gold ETF | Portfolio not loaded; TER not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 114564 | Axis Midcap Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 115068 | Axis Dynamic Term Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 115897 | Axis Gold Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 116471 | Axis Gilt Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 116894 | Axis Medium Term Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 117446 | Axis Banking and PSU Debt Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 117560 | Axis Focused Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 120388 | Axis Liquid Fund | Portfolio not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 120389 | Axis Liquid Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 120390 | Axis Liquid Fund | Portfolio not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 120391 | Axis Liquid Fund | Portfolio not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 120438 | Axis Banking and PSU Debt Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 120447 | Axis Gilt Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 120451 | Axis Dynamic Term Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 120465 | Axis Large Cap Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 120468 | Axis Focused Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 120473 | Axis Gold Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 120475 | Axis Medium Term Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 120480 | Axis Conservative Hybrid Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 120503 | Axis ELSS- Tax Saver Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 120505 | Axis Midcap Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 120510 | Axis Short Term Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 120513 | Axis Ultra Short to Short Term Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 120524 | Axis Multi Asset Allocation Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 125350 | Axis Small Cap Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 125354 | Axis Small Cap Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 128954 | Axis Liquid Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 130309 | Axis Credit Risk Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 130314 | Axis Credit Risk Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 130771 | Axis Arbitrage Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 130773 | Axis Arbitrage Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 135120 | Axis Equity Savings Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 135122 | Axis Equity Savings Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 135759 | Axis Children's Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 135762 | Axis Children's Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 135764 | Axis Children's Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 135766 | Axis Children's Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 141545 | Axis Nifty 50 ETF | Portfolio not loaded; TER not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 141588 | AXIS Corporate Bond Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 141593 | AXIS Corporate Bond Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 141642 | Axis Balanced Advantage Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 141644 | Axis Balanced Advantage Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 141925 | Axis Flexi Cap Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 141927 | Axis Flexi Cap Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 144393 | Axis Aggressive Hybrid Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 144394 | Axis Aggressive Hybrid Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 144754 | Axis Ultra Short Term Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 144759 | Axis Ultra Short Term Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 145110 | Axis Large & Mid Cap Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 145112 | Axis Large & Mid Cap Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 146675 | Axis Overnight Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 146676 | Axis Overnight Fund | Portfolio not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146677 | Axis Overnight Fund | Portfolio not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146678 | Axis Overnight Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 146679 | Axis Overnight Fund | Portfolio not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146680 | Axis Overnight Fund | Portfolio not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146681 | Axis Overnight Fund | Portfolio not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146682 | Axis Overnight Fund | Portfolio not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147567 | Axis Money Market Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 147568 | Axis Money Market Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 147665 | Axis Nifty 100 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 147666 | Axis Nifty 100 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 147823 | Axis Retirement Fund - Aggressive Plan | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 147825 | Axis Retirement Fund - Aggressive Plan | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 147826 | Axis Retirement Fund - Dynamic Plan | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 147828 | Axis Retirement Fund - Dynamic Plan | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 147830 | Axis Retirement Fund - Conservative Plan | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 147832 | Axis Retirement Fund - Conservative Plan | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 147889 | Axis Income Plus Arbitrage Omni FOF | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 147890 | Axis Income Plus Arbitrage Omni FOF | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 147928 | Axis ESG Integration Strategy Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 147929 | Axis ESG Integration Strategy Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 148485 | Axis Global Equity Alpha Fund of Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 148486 | Axis Global Equity Alpha Fund of Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 148559 | Axis NIFTY Bank ETF | Portfolio not loaded; TER not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148631 | Axis Innovation Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 148634 | Axis Innovation Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 148699 | Axis Greater China Equity Fund of Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 148701 | Axis Greater China Equity Fund of Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 148799 | Axis NIFTY IT ETF | Portfolio not loaded; TER not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148934 | Axis NIFTY Healthcare ETF | Portfolio not loaded; TER not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148953 | Axis Global Innovation Fund of Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 148954 | Axis Global Innovation Fund of Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 148992 | Axis Quant Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 148993 | Axis Quant Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149048 | Axis Floating Interest Rates Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 149049 | Axis Floating Interest Rates Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 149156 | Axis NIFTY India Consumption ETF | Portfolio not loaded; TER not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149166 | Axis Value Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149167 | Axis Value Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149371 | Axis Nifty 50 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 149373 | Axis Nifty 50 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 149382 | Axis Multicap Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149383 | Axis Multicap Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149466 | Axis Nifty Next 50 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 149467 | Axis Nifty Next 50 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 149844 | Axis Multi Factor Passive FoF | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 149847 | Axis Multi Factor Passive FoF | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 149872 | Axis CRISIL IBX SDL May 2027 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 149873 | Axis CRISIL IBX SDL May 2027 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 149894 | Axis Nifty Smallcap 50 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 149896 | Axis Nifty Smallcap 50 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 149936 | Axis Nifty Midcap 50 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 149938 | Axis Nifty Midcap 50 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 150610 | Axis Silver ETF | Portfolio not loaded; TER not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 150615 | Axis Silver Fund of Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 150617 | Axis Silver Fund of Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 150750 | Axis NASDAQ 100 US Specific Equity Passive FOF | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 150751 | Axis NASDAQ 100 US Specific Equity Passive FOF | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 150851 | Axis Nifty SDL September 2026 Debt Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 150854 | Axis Nifty SDL September 2026 Debt Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151178 | Axis Long Term Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 151179 | Axis Long Term Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 151297 | Axis CRISIL IBX 50:50 Gilt Plus SDL June 2028 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151300 | Axis CRISIL IBX 50:50 Gilt Plus SDL June 2028 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151366 | Axis Business Cycles Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 151368 | Axis Business Cycles Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 151433 | Axis Crisil IBX 50:50 Gilt Plus SDL September 2027 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151435 | Axis Crisil IBX 50:50 Gilt Plus SDL September 2027 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151585 | Axis BSE Sensex ETF | Portfolio not loaded; TER not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 151586 | Axis Fixed Term Plan - Series 113 (1228 Days) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 151588 | Axis Fixed Term Plan - Series 113 (1228 Days) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 151785 | Axis Nifty IT Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151787 | Axis Nifty IT Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 152202 | Axis India Manufacturing Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152205 | Axis India Manufacturing Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152239 | Axis US Specific Treasury Dynamic Debt Passive FOF | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 152240 | Axis US Specific Treasury Dynamic Debt Passive FOF | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 152421 | Axis BSE Sensex Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152422 | Axis BSE Sensex Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152629 | Axis Nifty Bank Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152632 | Axis Nifty Bank Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152730 | Axis Nifty 500 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152731 | Axis Nifty 500 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152804 | Axis Consumption Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152805 | Axis Consumption Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152886 | Axis CRISIL-IBX AAA Bond NBFC - Jun 2027 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152887 | Axis CRISIL-IBX AAA Bond NBFC - Jun 2027 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152949 | Axis Nifty500 Value 50 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152950 | Axis Nifty500 Value 50 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153050 | Axis CRISIL-IBX AAA Bond Financial Services - Sep 2027 Index Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153051 | Axis CRISIL-IBX AAA Bond Financial Services - Sep 2027 Index Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153083 | Axis Momentum Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153085 | Axis Momentum Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153172 | Axis CRISIL-IBX AAA Bond NBFC-HFC - Jun 2027 Index Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153174 | Axis CRISIL-IBX AAA Bond NBFC-HFC - Jun 2027 Index Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153244 | Axis Nifty500 Momentum 50 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153245 | Axis Nifty500 Momentum 50 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153414 | Axis Nifty500 Value 50 ETF | Portfolio not loaded; TER not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 153621 | Axis Services Opportunities Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153624 | Axis Services Opportunities Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153829 | Axis Nifty500 Quality 50 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153830 | Axis Nifty500 Quality 50 Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153879 | Axis CRISIL-IBX Financial Services 3-6 Months Debt Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153880 | Axis CRISIL-IBX Financial Services 3-6 Months Debt Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153924 | Axis Income Plus Arbitrage Passive FOF | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 153927 | Axis Income Plus Arbitrage Passive FOF | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 153960 | Axis Multi-Asset Omni FoF | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 153963 | Axis Multi-Asset Omni FoF | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 154077 | Axis Gold and Silver Passive FOF | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 154078 | Axis Gold and Silver Passive FOF | Portfolio not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 154170 | Axis BSE India Sector Leaders Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154171 | Axis BSE India Sector Leaders Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154326 | Axis Nifty India Defence Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154327 | Axis Nifty India Defence Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154348 | Axis Nifty Capital Markets Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154349 | Axis Nifty Capital Markets Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154459 | Axis Nifty50 Equal Weight Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154460 | Axis Nifty50 Equal Weight Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154594 | Axis Nifty Energy Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154597 | Axis Nifty Energy Index Fund | Portfolio not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154627 | Axis Nifty Energy ETF | Portfolio not loaded; TER not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 154738 | Axis Nifty500 Low Volatility 50 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154739 | Axis Nifty500 Low Volatility 50 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
