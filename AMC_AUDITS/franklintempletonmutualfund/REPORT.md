# Franklin Templeton Mutual Fund — data audit

Checked 2026-10-03T18:06:20.599662Z. Counts include plan and option variants.

| Data | Before | After |
|---|---:|---:|
| active | 196 | 196 |
| nav present | 137 | 137 |
| nav recent | 72 | 72 |
| portfolio present | 0 | 0 |
| portfolio valid | 0 | 0 |
| ter present | 72 | 72 |
| scored | 34 | 34 |

## Sync results

```json
{
  "metadata_corrected": 0,
  "nav_deferred": [
    "101246",
    "102441",
    "107247",
    "107248",
    "107249",
    "107250",
    "107251",
    "107252",
    "109574",
    "109575",
    "109576",
    "112304",
    "112305",
    "113135",
    "116153",
    "116154",
    "118495",
    "118496",
    "118528",
    "118529",
    "118530",
    "118552",
    "118553",
    "118554",
    "118555",
    "118560",
    "118561",
    "118562",
    "118565",
    "118566",
    "118567",
    "118568",
    "147954",
    "147955",
    "147956",
    "147957",
    "147958",
    "147959",
    "147960",
    "147961",
    "147962",
    "147963",
    "147964",
    "147965",
    "147966",
    "147967",
    "147968",
    "147969",
    "147970",
    "147971",
    "147972",
    "147973",
    "147974",
    "147975",
    "147976",
    "147977",
    "147978",
    "147979",
    "147980",
    "147981",
    "147982",
    "147983",
    "147984",
    "147985",
    "147986",
    "147987",
    "147988",
    "147989",
    "147990",
    "147991",
    "147992",
    "147993",
    "147994",
    "147995",
    "147996",
    "147997",
    "147998",
    "147999",
    "148000",
    "148001",
    "148002",
    "148003",
    "148004",
    "148005",
    "148006",
    "148007",
    "148008",
    "148009",
    "148010",
    "148011",
    "148012",
    "148013",
    "148014",
    "148015",
    "148016",
    "148017",
    "148018",
    "148303",
    "148304",
    "148305",
    "148306",
    "148307",
    "148308",
    "148309",
    "148310",
    "148311",
    "148312",
    "148313",
    "148314",
    "148315",
    "148316",
    "148317",
    "148318",
    "148319",
    "100498",
    "100499",
    "100503",
    "100504",
    "101232"
  ],
  "nav_rechecks": [
    {
      "code": "101236",
      "observations": 872,
      "source_end": "2025-05-02"
    },
    {
      "code": "101238",
      "observations": 872,
      "source_end": "2025-05-02"
    },
    {
      "code": "101242",
      "observations": 872,
      "source_end": "2025-05-02"
    },
    {
      "code": "101244",
      "observations": 872,
      "source_end": "2025-05-02"
    }
  ],
  "nav_unavailable": [
    {
      "code": "101237",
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
    "eligible": 123,
    "loaded": 72,
    "missing": 51
  },
  "factsheets": {
    "status": "adapter_required"
  },
  "scores": {
    "version": "fund-universe-1.0-category-reference",
    "as_of": "2026-10-02",
    "candidates": 72,
    "scored": 34
  }
}
```

## Outstanding source and calculation gaps

- NAV source checks queued: 119 records; daily retry rotates oldest checked first
- portfolios: 1 source errors (see portfolio source job)
- Category references remain provisional; official scheme benchmark verification is not inferred from data presence.
- Debt credit quality, duration and liquidity; passive AUM/liquidity; hybrid allocation stability still have unimplemented score components.
- Short inception histories and small peer groups cannot be fixed by fabricating observations.
- IDCW requires distributions for total-return scoring.
- Holdings HHI is per security; consolidated issuer groups still require issuer identity data.

Full per-fund evidence, source URLs, dates and score reasons are in `audit.json`.

| Code | Fund | Data gaps | Score reasons |
|---|---|---|---|
| 100471 | Franklin India Large Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 100473 | Franklin India Mid Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 100484 | Franklin India NSE Nifty 50 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 100493 | Franklin India Gilt Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 100496 | Templeton India Value Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 100498 | Franklin India Dynamic Accrual Fund (No. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 100499 | Franklin India Dynamic Accrual Fund (No. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 100503 | Franklin India Low Duration Fund (No. of Segregated Portfolios-2) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 100504 | Franklin India Low Duration Fund (No. of Segregated Portfolios-2) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 100520 | Franklin India Flexi Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 100522 | Franklin India Technology Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 100526 | Franklin India ELSS Tax Saver Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 100528 | Franklin India Corporate Bond Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 100536 | Franklin India Retirement Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 100550 | Franklin India Aggressive Hybrid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 100948 | Franklin India Conservative Hybrid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 101048 | Franklin India Floating Interest Rates Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 101232 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 101236 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 101237 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 101238 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 101242 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 101244 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 101246 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 101357 | Franklin India Money Market Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 101656 | Franklin India Dynamic Asset Allocation Active Fund of Funds | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 102441 | Franklin India Liquid Fund- Institution | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 102883 | Franklin India Large & Mid Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 103151 | Franklin India Opportunities Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 103360 | Franklin India Small Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 103678 | Franklin India Dividend Yield Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 105817 | Franklin India Focused Equity Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 106979 | Franklin Asian Equity Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 107247 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 107248 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 107249 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 107250 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 107251 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 107252 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 109574 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 109575 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 109576 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 112092 | Franklin Build India Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 112304 | Franklin India Income Opportunities Fund (no. of segregated portfolios- 2) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 112305 | Franklin India Income Opportunities Fund (no. of segregated portfolios- 2) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 113135 | Franklin India Low Duration Fund (No. of Segregated Portfolios-2) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 116153 | Franklin India Credit Risk Fund (No. of segregated portfolios-3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 116154 | Franklin India Credit Risk Fund (No. of segregated portfolios-3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 116633 | Franklin U. S. Opportunities Equity Active Fund of Funds | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 118494 | Templeton India Value Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 118495 | Franklin India Dynamic Accrual Fund (No. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 118496 | Franklin India Dynamic Accrual Fund (No. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 118498 | Franklin India Gilt Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 118506 | Franklin India Money Market Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 118508 | Franklin India Floating Interest Rates Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 118510 | Franklin India Large & Mid Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 118525 | Franklin India Small Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 118527 | Franklin India Dividend Yield Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 118528 | Franklin India Low Duration Fund (No. of Segregated Portfolios-2) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 118529 | Franklin India Low Duration Fund (No. of Segregated Portfolios-2) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 118530 | Franklin India Low Duration Fund (No. of Segregated Portfolios-2) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 118531 | Franklin India Large Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 118533 | Franklin India Mid Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 118535 | Franklin India Flexi Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 118537 | Franklin India Technology Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 118539 | Franklin India Opportunities Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 118540 | Franklin India ELSS Tax Saver Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 118543 | Franklin India Dynamic Asset Allocation Active Fund of Funds | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 118546 | Franklin India Aggressive Hybrid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 118548 | Franklin India Retirement Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 118551 | Franklin U. S. Opportunities Equity Active Fund of Funds | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 118552 | Franklin India Credit Risk Fund (No. of segregated portfolios-3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 118553 | Franklin India Credit Risk Fund (No. of segregated portfolios-3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 118554 | Franklin India Income Opportunities Fund (no. of segregated portfolios- 2) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 118555 | Franklin India Income Opportunities Fund (no. of segregated portfolios- 2) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 118557 | Franklin Build India Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 118559 | Franklin Asian Equity Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 118560 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 118561 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 118562 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 118564 | Franklin India Focused Equity Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 118565 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 118566 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 118567 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 118568 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 118569 | Franklin India Corporate Bond Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 118574 | Franklin India Conservative Hybrid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 118581 | Franklin India NSE Nifty 50 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 129006 | Franklin India Banking & PSU Debt Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 129008 | Franklin India Banking & PSU Debt Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 132987 | Franklin India Income Plus Arbitrage Active Fund of Funds | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 132989 | Franklin India Income Plus Arbitrage Active Fund of Funds | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 144461 | Franklin India Equity Savings Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 144466 | Franklin India Equity Savings Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 147954 | Franklin India Credit Risk Fund (No. of segregated portfolios-3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147955 | Franklin India Credit Risk Fund (No. of segregated portfolios-3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147956 | Franklin India Credit Risk Fund (No. of segregated portfolios-3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147957 | Franklin India Credit Risk Fund (No. of segregated portfolios-3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147958 | Franklin India Credit Risk Fund (No. of segregated portfolios-3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147959 | Franklin India Credit Risk Fund (No. of segregated portfolios-3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147960 | Franklin India Credit Risk Fund (No. of segregated portfolios-3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147961 | Franklin India Credit Risk Fund (No. of segregated portfolios-3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147962 | Franklin India Income Opportunities Fund (no. of segregated portfolios- 2) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147963 | Franklin India Income Opportunities Fund (no. of segregated portfolios- 2) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147964 | Franklin India Income Opportunities Fund (no. of segregated portfolios- 2) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147965 | Franklin India Income Opportunities Fund (no. of segregated portfolios- 2) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147966 | Franklin India Income Opportunities Fund (no. of segregated portfolios- 2) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147967 | Franklin India Income Opportunities Fund (no. of segregated portfolios- 2) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147968 | Franklin India Income Opportunities Fund (no. of segregated portfolios- 2) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147969 | Franklin India Income Opportunities Fund (no. of segregated portfolios- 2) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147970 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147971 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147972 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147973 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147974 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147975 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147976 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147977 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147978 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147979 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147980 | Franklin India Ultra Short Bond Fund (no. of segregated portfolio-1) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147981 | Franklin India Dynamic Accrual Fund (No. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147982 | Franklin India Dynamic Accrual Fund (No. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147983 | Franklin India Dynamic Accrual Fund (No. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147984 | Franklin India Dynamic Accrual Fund (No. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147985 | Franklin India Dynamic Accrual Fund (No. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147986 | Franklin India Dynamic Accrual Fund (No. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147987 | Franklin India Dynamic Accrual Fund (No. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147988 | Franklin India Dynamic Accrual Fund (No. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147989 | Franklin India Low Duration Fund (No. of Segregated Portfolios-2) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147990 | Franklin India Low Duration Fund (No. of Segregated Portfolios-2) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147991 | Franklin India Low Duration Fund (No. of Segregated Portfolios-2) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147992 | Franklin India Low Duration Fund (No. of Segregated Portfolios-2) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147993 | Franklin India Low Duration Fund (No. of Segregated Portfolios-2) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147994 | Franklin India Low Duration Fund (No. of Segregated Portfolios-2) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147995 | Franklin India Low Duration Fund (No. of Segregated Portfolios-2) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147996 | Franklin India Low Duration Fund (No. of Segregated Portfolios-2) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147997 | Franklin India Low Duration Fund (No. of Segregated Portfolios-2) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147998 | Franklin India Low Duration Fund (No. of Segregated Portfolios-2) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147999 | Franklin India Low Duration Fund (No. of Segregated Portfolios-2) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148000 | Franklin India Low Duration Fund (No. of Segregated Portfolios-2) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148001 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148002 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148003 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148004 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148005 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148006 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148007 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148008 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148009 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148010 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148011 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148012 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148013 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148014 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148015 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148016 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148017 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148018 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148303 | Franklin India Credit Risk Fund (No. of segregated portfolios-3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 148304 | Franklin India Credit Risk Fund (No. of segregated portfolios-3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 148305 | Franklin India Credit Risk Fund (No. of segregated portfolios-3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148306 | Franklin India Credit Risk Fund (No. of segregated portfolios-3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148307 | Franklin India Dynamic Accrual Fund (No. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 148308 | Franklin India Dynamic Accrual Fund (No. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 148309 | Franklin India Dynamic Accrual Fund (No. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148310 | Franklin India Dynamic Accrual Fund (No. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148311 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148312 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148313 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 148314 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 148315 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148316 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148317 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148318 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 148319 | Franklin India Short-Term Income Plan (no. of segregated portfolios- 3) | NAV history missing; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 150480 | Franklin India Balanced Advantage Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 150481 | Franklin India Balanced Advantage Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 152738 | Franklin India Multi Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152739 | Franklin India Multi Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152825 | Franklin India Ultra Short Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 152828 | Franklin India Ultra Short Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 152851 | Franklin India Medium to Long Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 152853 | Franklin India Medium to Long Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 153042 | Franklin India Arbitrage Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153043 | Franklin India Arbitrage Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153102 | Franklin India Long Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 153104 | Franklin India Long Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 153368 | Franklin India Ultra Short to Short Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 153371 | Franklin India Ultra Short to Short Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 153731 | Franklin India Multi Asset Allocation Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153733 | Franklin India Multi Asset Allocation Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153942 | Franklin India Multi-Factor Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153943 | Franklin India Multi-Factor Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154540 | Franklin India Short Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 154541 | Franklin India Short Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
