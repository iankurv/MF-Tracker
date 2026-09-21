# Benchmark comparison

## Phase 1 — data

The worker downloads five years of official NSE Indices data and stores one month-end observation plus an anniversary anchor. All active schemes receive a category reference mapping. Standard equity categories use NIFTY 100, LargeMidcap 250, Midcap 150, Smallcap 250, or NIFTY 500 TRI. Debt uses NIFTY Composite G-sec. Hybrid uses a monthly rebalanced 50:50 reference derived from the official NIFTY 500 TRI and Composite G-sec observations.

The sync is idempotent and refreshes once per day. Coverage is available at `/api/benchmarks/coverage`.

## Phase 2 — fund detail

Every Growth-option fund detail compares ₹10,000 invested in the fund and its category reference across the same observed dates. The table shows total return, CAGR, and drawdown. IDCW NAV is not treated as total return, so distribution options show an explicit unavailable message.

## Phase 3 — standalone tool

Open **Benchmark comparison**, search for a scheme, select a period, and compare it with its mapped reference. Category references are consistent comparisons and may differ from the benchmark declared in an individual scheme document.

Source: https://www.niftyindices.com/reports/historical-data
