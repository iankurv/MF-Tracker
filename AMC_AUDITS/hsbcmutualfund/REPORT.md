# HSBC Mutual Fund — data audit

Checked 2026-10-14T17:04:34.768079Z. Counts include plan and option variants.

| Data | Before | After |
|---|---:|---:|
| active | 175 | 175 |
| nav present | 175 | 175 |
| nav recent | 125 | 125 |
| portfolio present | 0 | 0 |
| portfolio valid | 0 | 0 |
| factsheet present | 0 | 0 |
| ter present | 101 | 101 |
| scored | 39 | 39 |

## Sync results

```json
{
  "metadata_corrected": 0,
  "nav_deferred": [
    "139091",
    "139092",
    "139093",
    "139363",
    "139365",
    "139366",
    "141204",
    "141205",
    "141206",
    "141467",
    "141468",
    "141469",
    "142085",
    "142086",
    "142087",
    "142739",
    "142740",
    "142741",
    "142742",
    "142989",
    "142990",
    "142991",
    "143049",
    "143050",
    "143051",
    "143052",
    "143667",
    "143668",
    "143669",
    "143670",
    "144115",
    "144116",
    "144117",
    "144118",
    "144555",
    "144556",
    "144557",
    "144558",
    "146101",
    "146102",
    "146103",
    "146104",
    "146485",
    "146486",
    "146487"
  ],
  "nav_rechecks": [
    {
      "code": "146488",
      "observations": 140,
      "source_end": "2022-05-04"
    },
    {
      "code": "147149",
      "observations": 169,
      "source_end": "2022-06-15"
    },
    {
      "code": "147150",
      "observations": 169,
      "source_end": "2022-06-15"
    },
    {
      "code": "147151",
      "observations": 169,
      "source_end": "2022-06-15"
    },
    {
      "code": "147152",
      "observations": 169,
      "source_end": "2022-06-15"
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
    "eligible": 101,
    "loaded": 101,
    "missing": 0
  },
  "factsheets": {
    "status": "adapter_required"
  },
  "scores": {
    "version": "fund-universe-1.0-category-reference",
    "as_of": "2026-10-13",
    "candidates": 72,
    "scored": 39
  }
}
```

## Outstanding source and calculation gaps

- NAV source checks queued: 45 records; daily retry rotates oldest checked first
- portfolios: 1 source errors (see portfolio source job)
- Category references remain provisional; official scheme benchmark verification is not inferred from data presence.
- Debt credit quality, duration and liquidity; passive AUM/liquidity; hybrid allocation stability still have unimplemented score components.
- Short inception histories and small peer groups cannot be fixed by fabricating observations.
- IDCW requires distributions for total-return scoring.
- Holdings HHI is per security; consolidated issuer groups still require issuer identity data.

Full per-fund evidence, source URLs, dates and score reasons are in `audit.json`.

| Code | Fund | Data gaps | Score reasons |
|---|---|---|---|
| 101594 | HSBC Large Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 101685 | HSBC Medium to Long Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 102252 | HSBC Flexi Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 102262 | HSBC Conservative Hybrid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 107988 | HSBC Global Emerging Markets Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 115116 | HSBC Brazil Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 118901 | HSBC Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 118902 | HSBC Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 118903 | HSBC Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 118904 | HSBC Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 118906 | HSBC Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 118907 | HSBC Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 118908 | HSBC Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 118909 | HSBC Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 120030 | HSBC Large Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 120035 | HSBC Brazil Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 120037 | HSBC Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 120038 | HSBC Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 120039 | HSBC Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 120040 | HSBC Liquid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 120043 | HSBC Global Emerging Markets Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 120046 | HSBC Flexi Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 120059 | HSBC Medium to Long Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 120073 | HSBC Conservative Hybrid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 127071 | HSBC Asia Pacific (Ex Japan) Dividend Yield Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 127073 | HSBC Asia Pacific (Ex Japan) Dividend Yield Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 129065 | HSBC Aggressive Hybrid Active FOF (erstwhile HSBC Managed Solutions India - Growth fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 129191 | HSBC Multi Asset Active FOF (erstwhile HSBC Managed Solutions India - Moderate Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 129193 | HSBC Multi Asset Active FOF (erstwhile HSBC Managed Solutions India - Moderate Fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 129195 | HSBC Income Plus Arbitrage Active FOF (erstwhile HSBC Managed Solution India - Conservative Plan) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 129197 | HSBC Income Plus Arbitrage Active FOF (erstwhile HSBC Managed Solution India - Conservative Plan) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 129200 | HSBC Aggressive Hybrid Active FOF (erstwhile HSBC Managed Solutions India - Growth fund) | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Current score model does not support this plan/option/category |
| 139091 | HSBC Fixed Term Series 125 (1114 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 139092 | HSBC Fixed Term Series 125 (1114 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 139093 | HSBC Fixed Term Series 125 (1114 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 139363 | HSBC Fixed Term Series 126 (1138 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 139365 | HSBC Fixed Term Series 126 (1138 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 139366 | HSBC Fixed Term Series 126 (1138 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 141204 | HSBC Fixed Term Series 128 (1106 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 141205 | HSBC Fixed Term Series 128 (1106 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 141206 | HSBC Fixed Term Series 128 (1106 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 141467 | HSBC Fixed Term Series 129 (1120 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 141468 | HSBC Fixed Term Series 129 (1120 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 141469 | HSBC Fixed Term Series 129 (1120 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 142085 | HSBC Fixed Term Series 130 (1204 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 142086 | HSBC Fixed Term Series 130 (1204 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 142087 | HSBC Fixed Term Series 130 (1204 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 142739 | HSBC Fixed Term Series 132 (1149 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 142740 | HSBC Fixed Term Series 132 (1149 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 142741 | HSBC Fixed Term Series 132 (1149 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 142742 | HSBC Fixed Term Series 132 (1149 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 142989 | HSBC Fixed Term Series 131 (1140 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 142990 | HSBC Fixed Term Series 131 (1140 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 142991 | HSBC Fixed Term Series 131 (1140 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 143049 | HSBC Fixed Term Series 133 (1134 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 143050 | HSBC Fixed Term Series 133 (1134 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 143051 | HSBC Fixed Term Series 133 (1134 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 143052 | HSBC Fixed Term Series 133 (1134 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 143667 | HSBC Fixed Term Series 134 (1118 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 143668 | HSBC Fixed Term Series 134 (1118 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 143669 | HSBC Fixed Term Series 134 (1118 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 143670 | HSBC Fixed Term Series 134 (1118 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 144115 | HSBC Fixed Term Series 135 (1117 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 144116 | HSBC Fixed Term Series 135 (1117 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 144117 | HSBC Fixed Term Series 135 (1117 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 144118 | HSBC Fixed Term Series 135 (1117 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 144555 | HSBC Fixed Term Series 136 (1145 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 144556 | HSBC Fixed Term Series 136 (1145 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 144557 | HSBC Fixed Term Series 136 (1145 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 144558 | HSBC Fixed Term Series 136 (1145 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146101 | HSBC Fixed Term Series 137 (1187 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146102 | HSBC Fixed Term Series 137 (1187 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146103 | HSBC Fixed Term Series 137 (1187 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146104 | HSBC Fixed Term Series 137 (1187 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146485 | HSBC Fixed Term Series 139 (1163 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146486 | HSBC Fixed Term Series 139 (1163 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146487 | HSBC Fixed Term Series 139 (1163 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146488 | HSBC Fixed Term Series 139 (1163 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 146771 | HSBC Large & Mid Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 146772 | HSBC Large & Mid Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 147149 | HSBC Fixed Term Series 140 (1147 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147150 | HSBC Fixed Term Series 140 (1147 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147151 | HSBC Fixed Term Series 140 (1147 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147152 | HSBC Fixed Term Series 140 (1147 days plan) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147287 | HSBC Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 147288 | HSBC Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147289 | HSBC Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147290 | HSBC Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 147291 | HSBC Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147296 | HSBC Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147300 | HSBC Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147301 | HSBC Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147907 | HSBC Ultra Short Term Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147908 | HSBC Ultra Short Term Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147909 | HSBC Ultra Short Term Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147910 | HSBC Ultra Short Term Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147911 | HSBC Ultra Short Term Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147912 | HSBC Ultra Short Term Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147915 | HSBC Ultra Short Term Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 147916 | HSBC Ultra Short Term Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 148409 | HSBC Focused Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 148411 | HSBC Focused Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 149963 | HSBC CRISIL IBX 50:50 Gilt Plus SDL Apr 2028 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 149966 | HSBC CRISIL IBX 50:50 Gilt Plus SDL Apr 2028 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 150499 | HSBC Overnight Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 150500 | HSBC Overnight Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 150501 | HSBC Overnight Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 150502 | HSBC Overnight Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 150992 | HSBC Corporate Bond Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 150996 | HSBC Corporate Bond Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 151013 | HSBC Gilt Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 151014 | HSBC Gilt Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 151034 | HSBC Midcap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 151036 | HSBC Midcap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 151037 | HSBC Infrastructure Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 151040 | HSBC Infrastructure Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 151043 | HSBC Credit Risk Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 151045 | HSBC Credit Risk Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 151048 | HSBC Money Market Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 151054 | HSBC Money Market Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 151058 | HSBC Equity Savings Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 151060 | HSBC Equity Savings Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 151062 | HSBC Short Term Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 151063 | HSBC Short Term Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 151064 | HSBC Short Term Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 151065 | HSBC Short Term Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 151067 | HSBC Short Term Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 151068 | HSBC Short Term Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 151069 | HSBC Short Term Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 151070 | HSBC Short Term Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 151071 | HSBC Short Term Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 151076 | HSBC ELSS Tax saver Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 151078 | HSBC ELSS Tax saver Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 151084 | HSBC Dynamic Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 151087 | HSBC Dynamic Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 151104 | HSBC Banking and PSU Debt Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 151107 | HSBC Banking and PSU Debt Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 151110 | HSBC Value Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 151113 | HSBC Value Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 151114 | HSBC Ultra Short to Short Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 151117 | HSBC Ultra Short to Short Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 151120 | HSBC Aggressive Hybrid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 151122 | HSBC Aggressive Hybrid Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 151127 | HSBC Balanced Advantage Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 151129 | HSBC Balanced Advantage Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 151130 | HSBC Small Cap Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 151131 | HSBC Small Cap Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 151132 | HSBC Small Cap Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 151133 | HSBC Small Cap Fund | Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 151134 | HSBC Arbitrage Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 151138 | HSBC Arbitrage Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: allocation_stability; Score component not available: portfolio_stewardship |
| 151142 | HSBC Business Cycles Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 151144 | HSBC Business Cycles Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 151146 | HSBC Medium Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 151149 | HSBC Medium Term Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: liquidity_stewardship |
| 151157 | HSBC NIFTY 50 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151158 | HSBC NIFTY 50 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151160 | HSBC NIFTY NEXT 50 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151162 | HSBC NIFTY NEXT 50 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151289 | HSBC Multi Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 151290 | HSBC Multi Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 151292 | HSBC Multi Cap Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 151479 | HSBC CRISIL IBX Gilt June 2027 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 151480 | HSBC CRISIL IBX Gilt June 2027 Index Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: aum_liquidity |
| 152027 | HSBC Consumption Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 152032 | HSBC Consumption Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Score component not available: portfolio_stewardship |
| 152378 | HSBC Multi Asset Allocation Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152380 | HSBC Multi Asset Allocation Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152829 | HSBC India Export Opportunities Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 152830 | HSBC India Export Opportunities Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153266 | HSBC Financial Services fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 153267 | HSBC Financial Services fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154294 | HSBC Gold ETF | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154295 | HSBC Gold ETF Fund of Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154298 | HSBC Gold ETF Fund of Fund | Portfolio not loaded; Official factsheet metadata not loaded; Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Fewer than 10 comparable peers; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
