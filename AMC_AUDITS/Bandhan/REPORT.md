# Bandhan Mutual Fund — source audit and repair

Updated 2026-10-02T05:52:56.389340Z. Reviewed all 218 database records (191 active, 27 inactive). Counts include plan/option variants; they are not unique underlying portfolios.

## Coverage

| Data | Before | After |
|---|---:|---:|
| NAV available | 190 | 190 |
| Recent NAV | 179 | 179 |
| Portfolio available | 36 | 184 |
| Latest portfolio reconciles to 95–105% of NAV | 34 | 184 |
| Total expense ratio (TER) | 134 | 175 |
| Research score | 54 | 54 |
| Official factsheet metadata | 0 | 180 |

## Repair completed

- Downloaded and archived 919 official workbooks. Retained the 12 published reporting months September 2025–August 2026; a newly launched fund naturally has fewer snapshots. September 2026 monthly portfolios were not published when checked.
- Matched renamed schemes using the official factsheet’s rename notices. Fixed ETF/FOF title detection and the Series 179 naming difference.
- Corrected duplicate cash/receivable components, preserved separate CCIL cash margin, removed numbered disclosure notes from holdings, and retained futures notionals separately from NAV assets.
- Remaining invalid historical snapshot count: 0. Latest portfolios reconcile for all 184 covered records.
- Refreshed AMFI TER using both current and legacy category labels. October Bandhan data was absent; used the latest published September observations. BER is recorded separately and is never substituted for TER.
- Ingested dated official AUM, benchmark names, managers, BER, AMC risk statistics and debt duration/maturity/YTM where disclosed. Preserved original workbooks/PDFs with hashes and source links.
- Recalculated Bandhan scores against the existing full peer universe; scores remain unavailable where histories, peers or required model components are insufficient.

## Coverage by asset segment

| Segment | Active | Valid latest portfolio | TER | Factsheet | Score |
|---|---:|---:|---:|---:|---:|
| Debt | 62 | 62 | 57 | 62 | 0 |
| Equity | 34 | 34 | 34 | 34 | 24 |
| Hybrid | 12 | 12 | 12 | 12 | 8 |
| Others | 83 | 76 | 72 | 72 | 22 |

## Remaining source gaps

| Code | Fund | Specific gap |
|---|---|---|
| 108694 | BANDHAN LIQUID Fund | NAV history missing; TER not loaded |
| 139582 | BANDHAN LIQUID Fund | TER not loaded |
| 139583 | BANDHAN LIQUID Fund | TER not loaded |
| 139584 | BANDHAN LIQUID Fund | TER not loaded |
| 139585 | BANDHAN LIQUID Fund | TER not loaded |
| 146081 | IDFC FIXED TERM PLAN SERIES - 167 (1202 DAYS) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded |
| 146082 | IDFC FIXED TERM PLAN SERIES - 167 (1202 DAYS) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded |
| 146087 | IDFC FIXED TERM PLAN SERIES - 167 (1202 DAYS) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded |
| 146695 | BANDHAN FIXED TERM PLAN SERIES - 179 (3652 DAYS) | TER not loaded; Official factsheet metadata not loaded |
| 146701 | BANDHAN FIXED TERM PLAN SERIES - 179 (3652 DAYS) | TER not loaded; Official factsheet metadata not loaded |
| 150744 | BANDHAN CRISIL IBX GILT APRIL 2026 INDEX FUND | Source NAV is stale; verify whether option still publishes NAV; Portfolio older than 60 days; TER not loaded; Official factsheet metadata not loaded |
| 150746 | BANDHAN CRISIL IBX GILT APRIL 2026 INDEX FUND | Source NAV is stale; verify whether option still publishes NAV; Portfolio older than 60 days; TER not loaded; Official factsheet metadata not loaded |
| 153316 | Bandhan Fixed Maturity Plan (FMP) - Series 209 (93 Days) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded |
| 153317 | Bandhan Fixed Maturity Plan (FMP) - Series 209 (93 Days) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded |
| 153318 | Bandhan Fixed Maturity Plan (FMP) - Series 209 (93 Days) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded |
| 153319 | Bandhan Fixed Maturity Plan (FMP) - Series 209 (93 Days) | Source NAV is stale; verify whether option still publishes NAV; Portfolio not loaded; TER not loaded; Official factsheet metadata not loaded |
| 153389 | Bandhan CRISIL-IBX 10:90 Gilt Plus SDL Index - Dec 2029 Fund | Source NAV is stale; verify whether option still publishes NAV |
| 153391 | Bandhan CRISIL-IBX 10:90 Gilt Plus SDL Index - Dec 2029 Fund | Source NAV is stale; verify whether option still publishes NAV |

- Seven missing portfolios are Series 167 (three records) and Series 209 (four records), whose historical NAV sources end in 2022 and 2025. Records are retained until lifecycle status is officially verified.
- April 2026 gilt index has historical portfolios but no new NAV after April 30, 2026. December 2029 gilt/SDL index source ends September 11, 2026 and remains flagged stale.
- Liquid option 108694 has no NAV observations in the requested five-year window. No values were invented.
- TER gaps include unsupported institutional/nonstandard plans and fixed-term/matured schemes. Plan ambiguity is not resolved by assigning another plan’s costs.
- Factsheet gaps concern older fixed-term/maturity series and the April 2026 index; Series 179 holdings were loaded even though it was absent from the current main factsheet.

## Score and portfolio calculation limits

- Category references remain provisional; official scheme benchmark verification is not inferred from data presence.
- Debt credit quality, duration and liquidity; passive AUM/liquidity; hybrid allocation stability still have unimplemented score components.
- Short inception histories and small peer groups cannot be fixed by fabricating observations.
- IDCW requires distributions for total-return scoring.
- AMFI current market-cap classification is used for historical holdings; historical cap classifications are not point-in-time.
- Futures notionals are retained separately; NAV-based holdings overlap does not represent full derivative exposure.
- Issuer aggregation and underlying FOF/ETF look-through remain incomplete; holding concentration is not an issuer-risk guarantee.
- AMC-reported risk and turnover figures are stored separately; the engine weight-change turnover proxy is not actual trading turnover.

A benchmark name does not verify its historical return series. Research scores still use provisional category references. Holding/sector names are stored in the portfolio disclosures; fund-of-funds overlap still needs underlying portfolio look-through.

## Worker and verification

Bandhan is explicitly queued in the existing Docker worker. It checks for a refresh after 25 days; transient failures retry after one day. Incremental runs revisit two published portfolio months and retain older snapshots. The job does not automatically authorize another AMC audit. Normal scheduled NAV jobs continue.

Verified with 48 backend tests, a full archived-workbook reparse, database reconciliation, API health and worker status checks. Docker sync runs independently of assistant tokens while Docker and this computer remain running.

## Official sources

- [Bandhan official site](https://bandhanmutual.com/)
- [August 2026 official factsheet](https://storage.googleapis.com/nonprod-static-assets-121to59kaawfgfi7bol/2026/09/5e4973af-bandhan-factsheet-august-2026.pdf)
- [AMFI expense ratios](https://www.amfiindia.com/ter-of-mf-schemes)

The adjacent `audit.json` contains per-record dates, source URLs, portfolio history, TER, factsheet metadata, score gaps and limitations.
