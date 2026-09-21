# Watchlist and fund comparison

The explorer now includes Watch and Compare controls beside each fund. Select two to four Growth funds, including funds on different result pages, then use the comparison bar. Clear removes selections; clicking Selected removes an individual fund.

The Watchlist navigation button opens saved funds. Watchlists persist in this browser's local storage, not the database; clearing browser data removes them. You can add saved funds to a comparison directly from the watchlist.

Comparison fetches only data already stored in the local API. It does not call providers or interrupt ingestion. It takes the intersection of observed NAV dates across all selected schemes, rebases each to ₹10,000 on the first shared date, and reports total return, annualized return (only after at least 365 days), and drawdown over that same series. The chart uses calendar dates, not observation index spacing. Category/plan differences are flagged; IDCW options are excluded because NAV alone does not represent total return.

Missing shared dates can understate drawdowns. These are historical fund comparisons, not benchmark comparisons or predictive investment scores. Benchmark TRI ingestion remains a subsequent phase.

Activate the frontend without restarting the API or downloader:

```sh
docker compose up -d --build --no-deps web
```

Tests: `node --test frontend/tests/comparison.test.mjs`.
