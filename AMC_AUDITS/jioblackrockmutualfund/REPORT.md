# Jio BlackRock Mutual Fund — data audit

Checked 2026-10-03T04:29:12.171425Z. Counts include plan and option variants.

| Data | Before | After |
|---|---:|---:|
| active | 25 | 25 |
| nav present | 25 | 25 |
| nav recent | 25 | 25 |
| portfolio present | 0 | 25 |
| portfolio valid | 0 | 25 |
| ter present | 24 | 24 |
| scored | 0 | 0 |

## Sync results

```json
{
  "metadata_corrected": 0,
  "nav_deferred": [],
  "portfolios": {
    "scope": "all",
    "months": 12,
    "sources_checked": 1,
    "sources_discovered": 1,
    "documents": 11,
    "funds_loaded": 25,
    "unmatched": 4,
    "errors": 0,
    "market_caps": 5427
  },
  "ter": {
    "month": "10-2026",
    "requested_months": [
      "10-2026",
      "09-2026"
    ],
    "eligible": 24,
    "loaded": 24,
    "missing": 0
  },
  "factsheets": {
    "funds": 30,
    "source": "https://cdnstorage-ddh3hqhvg3gyedd9.a02.azurefd.net/brcms/jioblackro-mu6h7un8-c1abc7.pdf",
    "as_of": "2026-08-31",
    "unmatched": []
  },
  "scores": {
    "version": "fund-universe-1.0-category-reference",
    "as_of": "2026-10-02",
    "candidates": 24,
    "scored": 0
  }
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
| 153649 | JioBlackRock Money Market Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 153787 | JioBlackRock Nifty 50 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153788 | JioBlackRock Nifty Midcap 150 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153789 | JioBlackRock Nifty Next 50 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153790 | JioBlackRock Nifty Smallcap 250 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153791 | JioBlackRock Nifty 8-13 yr G-Sec Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 153859 | JioBlackRock Flexi Cap Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154076 | JioBlackRock Arbitrage Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154079 | JioBlackRock Short Term Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 154081 | JioBlackRock Ultra Short to Short Term Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 154082 | JioBlackRock Sector Rotation Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154307 | JioBlackRock Large Cap Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154550 | JioBlackRock Nifty 50 ETF | TER not loaded; Official scheme benchmark return series not verified; IDCW distribution-adjusted returns unavailable; NAV-only returns are not total returns | Current score model does not support this plan/option/category |
| 154632 | JioBlackRock Large Cap Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154633 | JioBlackRock Nifty 50 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154634 | JioBlackRock Nifty Smallcap 250 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154635 | JioBlackRock Short Term Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 154636 | JioBlackRock Ultra Short to Short Term Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 154637 | JioBlackRock Sector Rotation Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154638 | JioBlackRock Arbitrage Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: allocation_stability; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154639 | JioBlackRock Money Market Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: downside_stability; Score component not available: credit_quality_concentration; Score component not available: duration_alignment; Score component not available: cost; Score component not available: liquidity_stewardship |
| 154641 | JioBlackRock Flexi Cap Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: consistency; Score component not available: downside_risk; Score component not available: benchmark_adjusted; Score component not available: cost; Score component not available: portfolio_stewardship |
| 154642 | JioBlackRock Nifty 8-13 yr G-Sec Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154643 | JioBlackRock Nifty Midcap 150 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
| 154644 | JioBlackRock Nifty Next 50 Index Fund | Official scheme benchmark return series not verified | Fewer than 36 aligned monthly returns; Score component not available: tracking; Score component not available: cost; Score component not available: aum_liquidity; Score component not available: operational_benchmark_fit |
