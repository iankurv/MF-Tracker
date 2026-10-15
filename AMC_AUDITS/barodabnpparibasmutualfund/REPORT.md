# Baroda BNP Paribas Mutual Fund — data audit

Checked 2026-10-14T16:51:34.143480Z. Counts include plan and option variants.

| Data | Before | After |
|---|---:|---:|
| active | 118 | 118 |
| nav present | 117 | 117 |
| nav recent | 109 | 109 |
| portfolio present | 112 | 112 |
| portfolio valid | 112 | 112 |
| factsheet present | 0 | 0 |
| ter present | 100 | 100 |
| scored | 32 | 32 |

## Sync results

```json
{
  "metadata_corrected": 0,
  "nav_deferred": [
    "101409",
    "139344",
    "142245",
    "142246"
  ],
  "nav_rechecks": [
    {
      "code": "142247",
      "observations": 1,
      "source_end": "2022-03-14"
    },
    {
      "code": "142248",
      "observations": 1,
      "source_end": "2022-03-14"
    },
    {
      "code": "151279",
      "observations": 860,
      "source_end": "2026-08-20"
    },
    {
      "code": "151283",
      "observations": 860,
      "source_end": "2026-08-20"
    }
  ],
  "nav_unavailable": [
    {
      "code": "116803",
      "reason": "No historical NAVs in requested date range"
    }
  ],
  "portfolios": {
    "scope": "all",
    "months": 2,
    "sources_checked": 1,
    "sources_discovered": 1,
    "documents": 1,
    "funds_loaded": 112,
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
    "eligible": 102,
    "loaded": 100,
    "missing": 2
  },
  "factsheets": {
    "status": "adapter_required"
  },
  "scores": {
    "version": "fund-universe-1.0-category-reference",
    "as_of": "2026-10-13",
    "candidates": 84,
    "scored": 32
  }
}
```

## Outstanding source and calculation gaps

- NAV source checks queued: 4 records; daily retry rotates oldest checked first
- Category references remain provisional; official scheme benchmark verification is not inferred from data presence.
- Debt credit quality, duration and liquidity; passive AUM/liquidity; hybrid allocation stability still have unimplemented score components.
- Short inception histories and small peer groups cannot be fixed by fabricating observations.
- IDCW requires distributions for total-return scoring.
- Holdings HHI is per security; consolidated issuer groups still require issuer identity data.

Full per-fund evidence, source URLs, dates and score reasons are in `audit.json`.

| Code | Fund | Data gaps | Score reasons |
|---|---|---|---|
| 101187 | BARODA BNP PARIBAS GILT FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 101407 | BARODA BNP PARIBAS LIQUID FUND | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 101408 | BARODA BNP PARIBAS LIQUID FUND | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 101409 | BARODA BNP PARIBAS LIQUID FUND | Source NAV is stale; verify whether option still publishes NAV; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 102020 | Baroda BNP Paribas Multi Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 111704 | BARODA BNP PARIBAS LIQUID FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 111705 | BARODA BNP PARIBAS LIQUID FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 111707 | BARODA BNP PARIBAS LIQUID FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 113036 | Baroda BNP Paribas Short Term Fund (the scheme has 2 segregated portfolios) | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 116803 | BARODA BNP PARIBAS LIQUID FUND | NAV history missing; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 117549 | Baroda BNP Paribas Banking and Financial Services Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 119333 | Baroda BNP Paribas Banking and Financial Services Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 119341 | BARODA BNP PARIBAS GILT FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 119354 | Baroda BNP Paribas Multi Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 119400 | Baroda BNP Paribas Short Term Fund (the scheme has 2 segregated portfolios) | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 119414 | BARODA BNP PARIBAS LIQUID FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 119415 | BARODA BNP PARIBAS LIQUID FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 119416 | BARODA BNP PARIBAS LIQUID FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 139344 | BARODA BNP PARIBAS LIQUID FUND | Source NAV is stale; verify whether option still publishes NAV; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 142245 | BARODA BNP PARIBAS LIQUID FUND | Source NAV is stale; verify whether option still publishes NAV; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 142246 | BARODA BNP PARIBAS LIQUID FUND | Source NAV is stale; verify whether option still publishes NAV; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 142247 | BARODA BNP PARIBAS LIQUID FUND | Source NAV is stale; verify whether option still publishes NAV; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 142248 | BARODA BNP PARIBAS LIQUID FUND | Source NAV is stale; verify whether option still publishes NAV; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 143464 | Baroda BNP Paribas Ultra Short Term Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 143508 | Baroda BNP Paribas Ultra Short Term Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 145387 | Baroda BNP Paribas Balanced Advantage Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 145396 | Baroda BNP Paribas Balanced Advantage Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 147193 | Baroda BNP Paribas Overnight Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 147194 | Baroda BNP Paribas Overnight Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147195 | Baroda BNP Paribas Overnight Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147196 | Baroda BNP Paribas Overnight Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 147197 | Baroda BNP Paribas Overnight Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147198 | Baroda BNP Paribas Overnight Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147377 | Baroda BNP Paribas Money Market Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 147382 | Baroda BNP Paribas Money Market Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 147494 | Baroda BNP Paribas Equity Savings Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 147496 | Baroda BNP Paribas Equity Savings Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 148471 | Baroda BNP Paribas Large and Mid Cap fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 148474 | Baroda BNP Paribas Large and Mid Cap fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 149140 | Baroda BNP Paribas Business Cycle Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 149141 | Baroda BNP Paribas Business Cycle Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 149988 | Baroda BNP Paribas Overnight Fund | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149989 | Baroda BNP Paribas Overnight Fund | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149990 | Baroda BNP Paribas Overnight Fund | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149991 | Baroda BNP Paribas Overnight Fund | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 150156 | Baroda BNP Paribas ELSS Tax Saver Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 150159 | Baroda BNP Paribas ELSS Tax Saver Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 150160 | BARODA BNP PARIBAS ULTRA SHORT TO SHORT TERM FUND | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 150165 | BARODA BNP PARIBAS ULTRA SHORT TO SHORT TERM FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 150169 | BARODA BNP PARIBAS ULTRA SHORT TO SHORT TERM FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 150172 | Baroda BNP Paribas Dynamic Term Fund | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 150173 | Baroda BNP Paribas Dynamic Term Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 150180 | Baroda BNP Paribas Dynamic Term Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 150185 | BARODA BNP PARIBAS LARGE CAP FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 150187 | BARODA BNP PARIBAS LARGE CAP FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 150203 | BARODA BNP PARIBAS CONSERVATIVE HYBRID FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 150206 | BARODA BNP PARIBAS CONSERVATIVE HYBRID FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 150209 | Baroda BNP Paribas Mid Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 150212 | Baroda BNP Paribas Mid Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 150229 | BARODA BNP PARIBAS CORPORATE BOND FUND | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 150235 | BARODA BNP PARIBAS CORPORATE BOND FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 150237 | BARODA BNP PARIBAS CORPORATE BOND FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 150250 | BARODA BNP PARIBAS ARBITRAGE FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability |
| 150251 | BARODA BNP PARIBAS ARBITRAGE FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability |
| 150258 | BARODA BNP PARIBAS AGGRESSIVE HYBRID FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability |
| 150260 | BARODA BNP PARIBAS AGGRESSIVE HYBRID FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability |
| 150263 | Baroda BNP Paribas Focused Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 150264 | Baroda BNP Paribas Focused Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 150266 | Baroda BNP Paribas India Consumption Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 150268 | Baroda BNP Paribas India Consumption Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 150284 | Baroda BNP Paribas Aqua Fund of Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 150285 | Baroda BNP Paribas Aqua Fund of Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 150385 | Baroda BNP Paribas Flexi Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 150387 | Baroda BNP Paribas Flexi Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 150863 | Baroda BNP Paribas Multi Asset Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 150865 | Baroda BNP Paribas Multi Asset Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 151279 | Baroda BNP Paribas Nifty SDL December 2026 Index Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 151283 | Baroda BNP Paribas Nifty SDL December 2026 Index Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 151574 | Baroda BNP Paribas NIFTY SDL December 2028 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151576 | Baroda BNP Paribas NIFTY SDL December 2028 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151747 | Baroda BNP Paribas Value Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 151755 | Baroda BNP Paribas Value Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 152128 | Baroda BNP Paribas Small Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152130 | Baroda BNP Paribas Small Cap Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152231 | Baroda BNP Paribas Gold ETF | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152329 | Baroda BNP Paribas Nifty 50 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152331 | Baroda BNP Paribas Nifty 50 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152470 | Baroda BNP Paribas Innovation Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152472 | Baroda BNP Paribas Innovation Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152625 | Baroda BNP Paribas Retirement Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 152628 | Baroda BNP Paribas Retirement Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 152683 | Baroda BNP Paribas Nifty Bank ETF | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152696 | Baroda BNP Paribas Manufacturing Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152697 | Baroda BNP Paribas Manufacturing Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152807 | Baroda BNP Paribas Dividend Yield Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152810 | Baroda BNP Paribas Dividend Yield Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152930 | Baroda BNP Paribas Nifty200 Momentum 30 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 152931 | Baroda BNP Paribas Nifty200 Momentum 30 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153000 | Baroda BNP Paribas Nifty Midcap 150 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153001 | Baroda BNP Paribas Nifty Midcap 150 Index Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153170 | Baroda BNP Paribas Children's Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 153171 | Baroda BNP Paribas Children's Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 153225 | Baroda BNP Paribas Energy Opportunities Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153226 | Baroda BNP Paribas Energy Opportunities Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153536 | Baroda BNP Paribas Income Plus Arbitrage Active Fund of Funds | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 153541 | Baroda BNP Paribas Income Plus Arbitrage Active Fund of Funds | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 153548 | Baroda BNP Paribas Multi Asset Active Fund of Funds | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 153552 | Baroda BNP Paribas Multi Asset Active Fund of Funds | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 153602 | Baroda BNP Paribas Health and Wellness Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153604 | Baroda BNP Paribas Health and Wellness Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153794 | Baroda BNP Paribas Gold ETF Fund of Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153795 | Baroda BNP Paribas Gold ETF Fund of Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153844 | Baroda BNP Paribas Business Conglomerates Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153847 | Baroda BNP Paribas Business Conglomerates Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154194 | Baroda BNP Paribas ESG Best-in-Class Strategy Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154195 | Baroda BNP Paribas ESG Best-in-Class Strategy Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154486 | Baroda BNP Paribas Services Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154490 | Baroda BNP Paribas Services Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
