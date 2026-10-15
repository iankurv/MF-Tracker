# Navi Mutual Fund — data audit

Checked 2026-10-14T17:42:58.993886Z. Counts include plan and option variants.

| Data | Before | After |
|---|---:|---:|
| active | 48 | 48 |
| nav present | 48 | 48 |
| nav recent | 44 | 44 |
| portfolio present | 0 | 0 |
| portfolio valid | 0 | 0 |
| factsheet present | 0 | 0 |
| ter present | 37 | 37 |
| scored | 16 | 16 |

## Sync results

```json
{
  "metadata_corrected": 0,
  "nav_deferred": [],
  "nav_rechecks": [
    {
      "code": "135652",
      "observations": 1113,
      "source_end": "2026-04-10"
    },
    {
      "code": "135653",
      "observations": 1113,
      "source_end": "2026-04-10"
    },
    {
      "code": "135654",
      "observations": 1113,
      "source_end": "2026-04-10"
    },
    {
      "code": "135655",
      "observations": 1113,
      "source_end": "2026-04-10"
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
    "eligible": 37,
    "loaded": 37,
    "missing": 0
  },
  "factsheets": {
    "status": "adapter_required"
  },
  "scores": {
    "version": "fund-universe-1.0-category-reference",
    "as_of": "2026-10-13",
    "candidates": 29,
    "scored": 16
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
| 112636 | Navi Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 112645 | Navi Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 112646 | Navi Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 112647 | Navi Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 119161 | Navi Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 119162 | Navi Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 119163 | Navi Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 119164 | Navi Liquid Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 135652 | Navi ELSS Tax Saver Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 135653 | Navi ELSS Tax Saver Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 135654 | Navi ELSS Tax Saver Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 135655 | Navi ELSS Tax Saver Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 135677 | Navi Large & Midcap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 135678 | Navi Large & Midcap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 139386 | Navi Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 140437 | Navi Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 143162 | Navi Aggressive Hybrid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 143163 | Navi Aggressive Hybrid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 143787 | Navi Flexi Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 143793 | Navi Flexi Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149039 | Navi Nifty 50 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 149040 | Navi Nifty 50 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 149447 | Navi Nifty Next 50 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 149448 | Navi Nifty Next 50 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 149804 | Navi Nifty Bank Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 149805 | Navi Nifty Bank Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 149830 | Navi Total Stock Market US Specific Equity Passive FoF | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149831 | Navi Total Stock Market US Specific Equity Passive FoF | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149892 | Navi Nifty Midcap 150 Index Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149893 | Navi Nifty Midcap 150 Index Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149910 | Navi NASDAQ100 US Specific Equity Passive FOF | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149911 | Navi NASDAQ100 US Specific Equity Passive FOF | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 150515 | Navi Nifty India Manufacturing Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 150516 | Navi Nifty India Manufacturing Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151471 | NAVI ELSS TAX SAVER NIFTY50 INDEX FUND | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 151472 | NAVI ELSS TAX SAVER NIFTY50 INDEX FUND | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152061 | NAVI BSE SENSEX INDEX FUND | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 152062 | NAVI BSE SENSEX INDEX FUND | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 152535 | Navi NiftyIT Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152536 | Navi NiftyIT Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152750 | Navi Nifty 500 Multicap 50:25:25 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152751 | Navi Nifty 500 Multicap 50:25:25 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153362 | Navi Nifty Smallcap250 Momentum Quality 100 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153363 | Navi Nifty Smallcap250 Momentum Quality 100 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154026 | Navi Nifty Midsmallcap 400 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154027 | Navi Nifty Midsmallcap 400 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154703 | Navi Nifty Reits & Realty Index fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154704 | Navi Nifty Reits & Realty Index fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
