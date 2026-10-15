# ITI Mutual Fund — data audit

Checked 2026-10-14T17:32:37.979632Z. Counts include plan and option variants.

| Data | Before | After |
|---|---:|---:|
| active | 62 | 62 |
| nav present | 62 | 62 |
| nav recent | 58 | 58 |
| portfolio present | 0 | 0 |
| portfolio valid | 0 | 0 |
| factsheet present | 0 | 0 |
| ter present | 62 | 62 |
| scored | 24 | 24 |

## Sync results

```json
{
  "metadata_corrected": 0,
  "nav_deferred": [],
  "nav_rechecks": [
    {
      "code": "147160",
      "observations": 469,
      "source_end": "2026-08-24"
    },
    {
      "code": "147707",
      "observations": 927,
      "source_end": "2026-08-24"
    },
    {
      "code": "147710",
      "observations": 727,
      "source_end": "2026-08-24"
    },
    {
      "code": "147715",
      "observations": 1140,
      "source_end": "2026-05-17"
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
    "eligible": 62,
    "loaded": 62,
    "missing": 0
  },
  "factsheets": {
    "status": "adapter_required"
  },
  "scores": {
    "version": "fund-universe-1.0-category-reference",
    "as_of": "2026-10-13",
    "candidates": 42,
    "scored": 24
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
| 147153 | ITI Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 147154 | ITI Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147155 | ITI Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147156 | ITI Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147157 | ITI Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 147158 | ITI Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147159 | ITI Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147160 | ITI Liquid Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147161 | ITI Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147162 | ITI Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147163 | ITI Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147164 | ITI Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147183 | ITI Multi Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 147184 | ITI Multi Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 147541 | ITI ELSS Tax Saver Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 147544 | ITI ELSS Tax Saver Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 147617 | ITI Arbitrage Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 147618 | ITI Arbitrage Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 147707 | ITI Overnight Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147708 | ITI Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147709 | ITI Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147710 | ITI Overnight Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147711 | ITI Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147712 | ITI Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147713 | ITI Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 147714 | ITI Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 147715 | ITI Overnight Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147716 | ITI Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147717 | ITI Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147718 | ITI Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147787 | ITI Balanced Advantage Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 147789 | ITI Balanced Advantage Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 147919 | ITI Small Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 147920 | ITI Small Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 148351 | ITI Large Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 148353 | ITI Large Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 148534 | ITI Banking & PSU Debt Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 148535 | ITI Banking & PSU Debt Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 148732 | ITI Mid Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 148733 | ITI Mid Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 148906 | ITI Ultra Short Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 148913 | ITI Ultra Short Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 148972 | ITI Value Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 148973 | ITI Value Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149021 | ITI Dynamic Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 149029 | ITI Dynamic Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 149268 | ITI Pharma and Healthcare Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149270 | ITI Pharma and Healthcare Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149321 | ITI Banking and Financial Services Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149324 | ITI Banking and Financial Services Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 151377 | ITI Flexi Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 151379 | ITI Flexi Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 151777 | ITI Focused Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 151778 | ITI Focused Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 152821 | ITI Large & Mid Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152824 | ITI Large & Mid Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153260 | ITI Bharat Consumption Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153263 | ITI Bharat Consumption Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154157 | ITI Business Cycle Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154159 | ITI Business Cycle Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154498 | ITI Multi Asset Allocation Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154500 | ITI Multi Asset Allocation Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
