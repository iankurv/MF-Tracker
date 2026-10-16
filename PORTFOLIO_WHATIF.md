# What-If portfolio workspace

Open the What-If portfolio tab, add funds (or use + Scenario in Fund explorer / Category shortlist), enter investment and percentage or rupee allocations, then Analyze combination. Allocations must total 100%. Keep this fund pins a holding against replacement.

The analysis combines actual disclosures in a common reporting month and leaves missing allocation uncovered. It shows shared securities, pair overlap, combined holdings, sectors, market cap, categories, fund houses, TER, user-configured concentration alerts and data gaps. Cash/repo/margins/current assets are excluded from security overlap and concentration. Disclosures totaling outside 95–105% of NAV are withheld as invalid imports, not counted as complete coverage. ISIN is preferred; normalized exact names are the fallback. Security HHI is not consolidated issuer concentration.

History uses only observed NAV dates common to all selected funds, supports buy-and-hold and annual rebalancing, and rebases return charts to zero. Shorter history is flagged. Only Growth options are backtested; distribution-adjusted IDCW history is unavailable. Volatility requires 36 consecutive monthly returns; pair correlation requires 12. Taxes, exit loads and transaction cashflows are excluded.

Find peers screens up to 20 currently scored peers in the same category, segment, plan and option. Passive and thematic replacements require further mandate validation before suggestions are enabled. Suggestions require complete, fresh holdings in the same reporting month as the original scenario. They compare whole-portfolio overlap, top-10 concentration and TER; adopting a peer reruns the historical analysis. These comparisons do not assert superior future returns or client suitability.

Save revision persists configuration and frozen results in PostgreSQL. Existing revisions remain unchanged and concurrent stale saves are rejected. Export scenario downloads the complete evidence as JSON; Print report uses the browser’s print/PDF facility. Saved-revision comparisons show coverage, reporting month and return metrics side by side.

The API routes are `/api/whatif/analyze`, `/alternatives`, `/scenarios`, and `/scenarios/{id}/{revision}` (all under `/api/whatif`). Migration 006 adds the scenario table without changing existing NAV or holdings data. No new dependencies.

Next extensions: client goal/risk suitability assessment, validated asset-class targets, aligned-period scenario comparison and transaction-aware tax/exit-load estimates. Current concentration limits are editable research settings, not a suitability model.
