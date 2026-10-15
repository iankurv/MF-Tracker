# Bank of India Mutual Fund — data audit

Checked 2026-10-14T16:37:53.766047Z. Counts include plan and option variants.

| Data | Before | After |
|---|---:|---:|
| active | 73 | 73 |
| nav present | 73 | 73 |
| nav recent | 68 | 68 |
| portfolio present | 73 | 73 |
| portfolio valid | 73 | 73 |
| factsheet present | 0 | 0 |
| ter present | 58 | 58 |
| scored | 22 | 22 |

## Sync results

```json
{
  "metadata_corrected": 0,
  "nav_deferred": [],
  "nav_rechecks": [
    {
      "code": "141887",
      "observations": 46,
      "source_end": "2021-11-30"
    },
    {
      "code": "141888",
      "observations": 46,
      "source_end": "2021-11-30"
    },
    {
      "code": "141889",
      "observations": 46,
      "source_end": "2021-11-30"
    },
    {
      "code": "141890",
      "observations": 46,
      "source_end": "2021-11-30"
    },
    {
      "code": "147947",
      "observations": 511,
      "source_end": "2026-01-29"
    }
  ],
  "portfolios": {
    "scope": "all",
    "months": 2,
    "sources_checked": 1,
    "sources_discovered": 1,
    "documents": 8,
    "funds_loaded": 73,
    "unmatched": 26,
    "errors": 3,
    "market_caps": 5427
  },
  "ter": {
    "month": "10-2026",
    "requested_months": [
      "10-2026",
      "09-2026"
    ],
    "eligible": 62,
    "loaded": 58,
    "missing": 4
  },
  "factsheets": {
    "status": "adapter_required"
  },
  "scores": {
    "version": "fund-universe-1.0-category-reference",
    "as_of": "2026-10-13",
    "candidates": 46,
    "scored": 22
  }
}
```

## Outstanding source and calculation gaps

- portfolios: 3 source errors (see portfolio source job)
- Category references remain provisional; official scheme benchmark verification is not inferred from data presence.
- Debt credit quality, duration and liquidity; passive AUM/liquidity; hybrid allocation stability still have unimplemented score components.
- Short inception histories and small peer groups cannot be fixed by fabricating observations.
- IDCW requires distributions for total-return scoring.
- Holdings HHI is per security; consolidated issuer groups still require issuer identity data.

Full per-fund evidence, source URLs, dates and score reasons are in `audit.json`.

| Code | Fund | Data gaps | Score reasons |
|---|---|---|---|
| 109254 | BANK OF INDIA LIQUID FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 109255 | BANK OF INDIA LIQUID FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 109269 | BANK OF INDIA ULTRA SHORT TERM FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 110599 | BANK OF INDIA LARGE & MID CAP FUND | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 110603 | BANK OF INDIA LARGE & MID CAP FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 111585 | BANK OF INDIA SHORT TERM FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 111709 | BANK OF INDIA ELSS TAX SAVER FUND | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 111710 | BANK OF INDIA ELSS TAX SAVER FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 111712 | BANK OF INDIA CONSERVATIVE HYBRID FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 111715 | BANK OF INDIA CONSERVATIVE HYBRID FUND | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 111971 | BANK OF INDIA LIQUID FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 112359 | BANK OF INDIA MANUFACTURING & INFRASTRUCTURE FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 119350 | BANK OF INDIA LARGE & MID CAP FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 119351 | BANK OF INDIA ELSS TAX SAVER FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 119364 | BANK OF INDIA MANUFACTURING & INFRASTRUCTURE FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 119368 | BANK OF INDIA LIQUID FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 119369 | BANK OF INDIA LIQUID FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 119370 | BANK OF INDIA LIQUID FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 119379 | BANK OF INDIA ULTRA SHORT TERM FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 119382 | BANK OF INDIA SHORT TERM FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 119393 | BANK OF INDIA CONSERVATIVE HYBRID FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 127849 | BANK OF INDIA BALANCED ADVANTAGE FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 127850 | BANK OF INDIA BALANCED ADVANTAGE FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 133867 | BANK OF INDIA CREDIT RISK FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 133868 | BANK OF INDIA CREDIT RISK FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 139527 | BANK OF INDIA AGGRESSIVE HYBRID FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability |
| 139529 | BANK OF INDIA AGGRESSIVE HYBRID FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability |
| 141887 | BANK OF INDIA LIQUID FUND | Source NAV is stale; verify whether option still publishes NAV; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 141888 | BANK OF INDIA LIQUID FUND | Source NAV is stale; verify whether option still publishes NAV; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 141889 | BANK OF INDIA LIQUID FUND | Source NAV is stale; verify whether option still publishes NAV; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 141890 | BANK OF INDIA LIQUID FUND | Source NAV is stale; verify whether option still publishes NAV; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 141950 | BANK OF INDIA MID CAP TAX FUND SERIES 1 | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 141952 | BANK OF INDIA MID CAP TAX FUND SERIES 1 | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 143614 | BANK OF INDIA ARBITRAGE FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability |
| 143620 | BANK OF INDIA ARBITRAGE FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability |
| 144314 | BANK OF INDIA MID CAP TAX FUND Series 2 | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 144315 | BANK OF INDIA MID CAP TAX FUND Series 2 | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 145677 | BANK OF INDIA SMALL CAP FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 145678 | BANK OF INDIA SMALL CAP FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 147936 | BANK OF INDIA OVERNIGHT FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 147947 | BANK OF INDIA OVERNIGHT FUND | Source NAV is stale; verify whether option still publishes NAV; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147948 | BANK OF INDIA OVERNIGHT FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147949 | BANK OF INDIA OVERNIGHT FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147950 | BANK OF INDIA OVERNIGHT FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147951 | BANK OF INDIA OVERNIGHT FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 147952 | BANK OF INDIA OVERNIGHT FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147953 | BANK OF INDIA OVERNIGHT FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148404 | BANK OF INDIA FLEXI CAP FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 148405 | BANK OF INDIA FLEXI CAP FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 148980 | BANK OF INDIA LARGE CAP FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 148982 | BANK OF INDIA LARGE CAP FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 149412 | BANK OF INDIA OVERNIGHT FUND | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149413 | BANK OF INDIA OVERNIGHT FUND | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149414 | BANK OF INDIA OVERNIGHT FUND | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149415 | BANK OF INDIA OVERNIGHT FUND | TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 151443 | BANK OF INDIA MULTI CAP FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 151445 | BANK OF INDIA MULTI CAP FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified |  |
| 152396 | Bank of India Multi Asset Allocation Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152398 | Bank of India Multi Asset Allocation Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152789 | Bank of India Business Cycle Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152790 | Bank of India Business Cycle Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153139 | Bank of India Consumption Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153140 | Bank of India Consumption Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153293 | Bank of India Money Market Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 153294 | Bank of India Money Market Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 153726 | BANK OF INDIA MID CAP FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153728 | BANK OF INDIA MID CAP FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154093 | Bank of India Banking & Financial Services Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154095 | Bank of India Banking & Financial Services Fund | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154693 | BANK OF INDIA VALUE FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154694 | BANK OF INDIA VALUE FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 154695 | BANK OF INDIA VALUE FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154696 | BANK OF INDIA VALUE FUND | Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
