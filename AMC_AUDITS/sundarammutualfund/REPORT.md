# Sundaram Mutual Fund — data audit

Checked 2026-10-14T18:03:32.391257Z. Counts include plan and option variants.

| Data | Before | After |
|---|---:|---:|
| active | 127 | 127 |
| nav present | 127 | 127 |
| nav recent | 99 | 99 |
| portfolio present | 0 | 0 |
| portfolio valid | 0 | 0 |
| factsheet present | 0 | 0 |
| ter present | 91 | 91 |
| scored | 39 | 39 |

## Sync results

```json
{
  "metadata_corrected": 0,
  "nav_deferred": [
    "149745",
    "100608",
    "100781",
    "109061",
    "133322",
    "133323",
    "133324",
    "133325",
    "135681",
    "135682",
    "135683",
    "135684",
    "146953",
    "146954",
    "146955",
    "146956",
    "146958",
    "146964",
    "149658",
    "149659",
    "149663",
    "149665",
    "149737"
  ],
  "nav_rechecks": [
    {
      "code": "149738",
      "observations": 856,
      "source_end": "2024-09-13"
    },
    {
      "code": "149739",
      "observations": 856,
      "source_end": "2024-09-13"
    },
    {
      "code": "149740",
      "observations": 1102,
      "source_end": "2025-06-27"
    },
    {
      "code": "149742",
      "observations": 1102,
      "source_end": "2025-06-27"
    },
    {
      "code": "149744",
      "observations": 1102,
      "source_end": "2025-06-27"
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
    "eligible": 91,
    "loaded": 91,
    "missing": 0
  },
  "factsheets": {
    "status": "adapter_required"
  },
  "scores": {
    "version": "fund-universe-1.0-category-reference",
    "as_of": "2026-10-14",
    "candidates": 65,
    "scored": 39
  }
}
```

## Outstanding source and calculation gaps

- NAV source checks queued: 23 records; daily retry rotates oldest checked first
- portfolios: 1 source errors (see portfolio source job)
- Category references remain provisional; official scheme benchmark verification is not inferred from data presence.
- Debt credit quality, duration and liquidity; passive AUM/liquidity; hybrid allocation stability still have unimplemented score components.
- Short inception histories and small peer groups cannot be fixed by fabricating observations.
- IDCW requires distributions for total-return scoring.
- Holdings HHI is per security; consolidated issuer groups still require issuer identity data.

Full per-fund evidence, source URLs, dates and score reasons are in `audit.json`.

| Code | Fund | Data gaps | Score reasons |
|---|---|---|---|
| 100603 | Sundaram Medium Term Fund (Formerly Known as Sundaram Medium Duration Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 100608 | Sundaram Medium Term Fund (Formerly Known as Sundaram Medium Duration Fund) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 100781 | Sundaram Banking and PSU Debt Fund (Formerly Known as Sundaram Banking and PSU Fund) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 100784 | Sundaram Banking and PSU Debt Fund (Formerly Known as Sundaram Banking and PSU Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 100789 | Sundaram Corporate Bond Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 100795 | Sundaram Small Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 101539 | Sundaram Mid Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 101853 | Sundaram Value Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 102142 | Sundaram Consumption Fund (Formerly Known as Sundaram Rural and Consumption Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 105001 | Sundaram Large and Midcap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 106370 | Sundaram Global Brand Theme-Equity Active FOF | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 109059 | Sundaram Financial Services Opportunities Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 109061 | Sundaram Financial Services Opportunities Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 112868 | Sundaram Conservative Hybrid Fund (Formerly Known as Sundaram Debt Oriented Hybrid Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 119549 | Sundaram Value Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 119566 | Sundaram Large and Midcap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 119581 | Sundaram Mid Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 119588 | Sundaram Small Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 119589 | Sundaram Small Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 119595 | Sundaram Consumption Fund (Formerly Known as Sundaram Rural and Consumption Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 119597 | Sundaram Financial Services Opportunities Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 119602 | Sundaram Global Brand Theme-Equity Active FOF | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 119621 | Sundaram Corporate Bond Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 119625 | Sundaram Banking and PSU Debt Fund (Formerly Known as Sundaram Banking and PSU Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 119635 | Sundaram Conservative Hybrid Fund (Formerly Known as Sundaram Debt Oriented Hybrid Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 119675 | Sundaram Medium Term Fund (Formerly Known as Sundaram Medium Duration Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 129212 | Sundaram Infrastructure Advantage Fund (Erstwhile Sundaram Capex Opportunities) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 129213 | Sundaram Infrastructure Advantage Fund (Erstwhile Sundaram Capex Opportunities) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 133322 | Sundaram Long Term Tax Advantage Fund Series I (10 years) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 133323 | Sundaram Long Term Tax Advantage Fund Series I (10 years) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 133324 | Sundaram Long Term Tax Advantage Fund Series I (10 years) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 133325 | Sundaram Long Term Tax Advantage Fund Series I (10 years) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 135681 | SUNDARAM LONG TERM TAX ADVANTAGE SERIES II | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 135682 | SUNDARAM LONG TERM TAX ADVANTAGE SERIES II | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 135683 | SUNDARAM LONG TERM TAX ADVANTAGE SERIES II | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 135684 | SUNDARAM LONG TERM TAX ADVANTAGE SERIES II | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 139709 | SUNDARAM LONG TERM MICRO CAP TAX ADVANTAGE FUND SERIES III | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 139710 | SUNDARAM LONG TERM MICRO CAP TAX ADVANTAGE FUND SERIES III | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 139711 | SUNDARAM LONG TERM MICRO CAP TAX ADVANTAGE FUND SERIES III | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 139712 | SUNDARAM LONG TERM MICRO CAP TAX ADVANTAGE FUND SERIES III | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 139989 | SUNDARAM LONG TERM MICRO CAP TAX ADVANTAGE FUND SERIES IV | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 139990 | SUNDARAM LONG TERM MICRO CAP TAX ADVANTAGE FUND SERIES IV | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 139991 | SUNDARAM LONG TERM MICRO CAP TAX ADVANTAGE FUND SERIES IV | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 139992 | SUNDARAM LONG TERM MICRO CAP TAX ADVANTAGE FUND SERIES IV | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 141139 | SUNDARAM LONG TERM MICRO CAP TAX ADVANTAGE SERIES V | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 141140 | SUNDARAM LONG TERM MICRO CAP TAX ADVANTAGE SERIES V | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 141141 | SUNDARAM LONG TERM MICRO CAP TAX ADVANTAGE SERIES V | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 141142 | SUNDARAM LONG TERM MICRO CAP TAX ADVANTAGE SERIES V | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 141564 | SUNDARAM LONG TERM MICRO CAP TAX ADVANTAGE FUND SERIES VI | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 141565 | SUNDARAM LONG TERM MICRO CAP TAX ADVANTAGE FUND SERIES VI | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 141566 | SUNDARAM LONG TERM MICRO CAP TAX ADVANTAGE FUND SERIES VI | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 141567 | SUNDARAM LONG TERM MICRO CAP TAX ADVANTAGE FUND SERIES VI | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 142151 | Sundaram Long Term Tax Advantage Fund Series III | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 142152 | Sundaram Long Term Tax Advantage Fund Series III | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 142153 | Sundaram Long Term Tax Advantage Fund Series III | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 142154 | Sundaram Long Term Tax Advantage Fund Series III | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 143077 | Sundaram Long Term Tax Advantage Fund Series IV | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 143078 | Sundaram Long Term Tax Advantage Fund Series IV | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 143079 | Sundaram Long Term Tax Advantage Fund Series IV | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 143080 | Sundaram Long Term Tax Advantage Fund Series IV | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 144835 | Sundaram Services Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 144838 | Sundaram Services Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 145042 | Sundaram Money Market Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 145050 | Sundaram Money Market Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 146953 | Sundaram Overnight Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146954 | Sundaram Overnight Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146955 | Sundaram Overnight Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146956 | Sundaram Overnight Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146957 | Sundaram Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146958 | Sundaram Overnight Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146959 | Sundaram Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 146960 | Sundaram Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146961 | Sundaram Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146962 | Sundaram Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146963 | Sundaram Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 146964 | Sundaram Overnight Fund | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148504 | Sundaram Large Cap Fund ( Formerly Know as Sundaram Blue Chip Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 148507 | Sundaram Large Cap Fund ( Formerly Know as Sundaram Blue Chip Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149481 | Sundaram Nifty 100 Equal Weight Fund (Formerly Known as Principal Nifty 100 Equal Weight Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 149483 | Sundaram Nifty 100 Equal Weight Fund (Formerly Known as Principal Nifty 100 Equal Weight Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 149519 | Sundaram Ultra Short to Short Term Fund (Formerly Known as Sundaram Low Duration Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 149526 | Sundaram Ultra Short to Short Term Fund (Formerly Known as Sundaram Low Duration Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 149532 | Sundaram Focused Fund (Formerly Known as Principal Focused Multicap Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149533 | Sundaram Focused Fund (Formerly Known as Principal Focused Multicap Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149535 | Sundaram Ultra Short Term Fund (Formerly Known as Sundaram Ultra Short Duration Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 149539 | Sundaram Ultra Short Term Fund (Formerly Known as Sundaram Ultra Short Duration Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 149550 | Sundaram Arbitrage Fund(Formerly Known as Prinicpal Arbitrage Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 149552 | Sundaram Arbitrage Fund(Formerly Known as Prinicpal Arbitrage Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 149569 | Sundaram ELSS Tax Saver Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149570 | Sundaram ELSS Tax Saver Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149585 | Sundaram Short Term Fund (Formerly Known as Sundaram Short Duration Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 149587 | Sundaram Short Term Fund (Formerly Known as Sundaram Short Duration Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 149599 | Sundaram Aggressive Hybrid Fund (Formerly Known as Principal Hybrid Equity Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 149601 | Sundaram Aggressive Hybrid Fund (Formerly Known as Principal Hybrid Equity Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 149658 | Sundaram Liquid Fund (Formerly Known as Principal Cash Management Fund) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149659 | Sundaram Liquid Fund (Formerly Known as Principal Cash Management Fund) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149660 | Sundaram Liquid Fund (Formerly Known as Principal Cash Management Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149661 | Sundaram Liquid Fund (Formerly Known as Principal Cash Management Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 149662 | Sundaram Liquid Fund (Formerly Known as Principal Cash Management Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149663 | Sundaram Liquid Fund (Formerly Known as Principal Cash Management Fund) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149664 | Sundaram Liquid Fund (Formerly Known as Principal Cash Management Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 149665 | Sundaram Liquid Fund (Formerly Known as Principal Cash Management Fund) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149667 | Sundaram Multi Cap Fund (Formerly Known as Principal Multi Cap Growth Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149669 | Sundaram Multi Cap Fund (Formerly Known as Principal Multi Cap Growth Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149674 | Sundaram Equity Savings Fund (Formerly Known as Principal Equity Savings Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 149679 | Sundaram Equity Savings Fund (Formerly Known as Principal Equity Savings Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 149697 | Sundaram Dividend Yield Fund (Formerly Known as Principal Dividend Yield Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 149700 | Sundaram Dividend Yield Fund (Formerly Known as Principal Dividend Yield Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 149715 | Sundaram Dynamic Asset Allocation Fund (Formerly Known as Sundaram Balanced Advantage Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 149717 | Sundaram Dynamic Asset Allocation Fund (Formerly Known as Sundaram Balanced Advantage Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 149737 | Sundaram Liquid Fund (Formerly Known as Principal Cash Management Fund) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149738 | Sundaram Liquid Fund (Formerly Known as Principal Cash Management Fund) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149739 | Sundaram Liquid Fund (Formerly Known as Principal Cash Management Fund) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149740 | Sundaram Liquid Fund (Formerly Known as Principal Cash Management Fund) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149742 | Sundaram Liquid Fund (Formerly Known as Principal Cash Management Fund) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149744 | Sundaram Liquid Fund (Formerly Known as Principal Cash Management Fund) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 149745 | Sundaram Liquid Fund (Formerly Known as Principal Cash Management Fund) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 150568 | Sundaram Flexicap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 150571 | Sundaram Flexicap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 152311 | Sundaram Multi Asset Allocation Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152314 | Sundaram Multi Asset Allocation Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152677 | Sundaram Business Cycle Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152678 | Sundaram Business Cycle Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153667 | Sundaram Multi-Factor Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153669 | Sundaram Multi-Factor Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154123 | Sundaram Income Plus Arbitrage Active FoF | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 154127 | Sundaram Income Plus Arbitrage Active FoF | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
