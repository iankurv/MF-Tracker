# Research score implementation plan

## Current implementation

- 9,109 active schemes and 4,385,600 NAV rows.
- Five-year processing and category-reference mapping complete for all active schemes.
- Seven category references with about 61 monthly observations each.
- Fund-universe v1 evaluates 3,008 eligible schemes: 1,141 active equity, 981 passive/index/ETF, 556 debt, and 330 hybrid.
- Latest official AMFI TER is loaded across Equity, Debt, Hybrid, and Other segments.
- Current score coverage: 773 active-equity, 394 passive, and 205 hybrid schemes pass their family-specific gates. Debt scores remain withheld because credit quality, duration/PRC, AUM, and liquidity inputs are unavailable.
- Scores use category-reference TRI data and therefore remain provisional; official scheme benchmarks and portfolio/stewardship inputs are still required.

The current NAV and category-reference data supports a provisional quantitative score for eligible Growth schemes. It does not support a publishable overall research score because costs, official scheme benchmarks, AUM, portfolio, risk, manager, and mandate data are absent.

## Product model

Keep two outputs separate:

1. **Goal fit:** filters funds by investment horizon, risk tolerance, liquidity/lock-in, asset class, and tax constraints.
2. **Research score:** ranks funds only inside the same canonical category, plan type, and option after goal-fit filtering.

Every score must show its peer cohort, as-of date, methodology version, input coverage, freshness, and component breakdown. Missing inputs never receive zero or get silently reweighted away.

## Data still required

| Input | Why it is needed | Preferred source | Refresh |
| --- | --- | --- | --- |
| Canonical scheme identity, ISIN, plan, option, inception and status | Deduplication and valid peer groups | AMFI NAV universe plus Scheme Summary Documents | Daily/monthly |
| Official Tier-1/Tier-2 TRI benchmark with effective dates | Valid alpha, beta, capture and rolling excess | Scheme Summary Documents/AMC disclosures; official index providers for TRI | Monthly/change-driven |
| TER/BER and transaction costs | Cost score; separate Direct and Regular plans | AMFI TER disclosure | Daily snapshot, monthly history |
| Scheme AUM/AAUM | Capacity, liquidity and closure risk | AMFI/AMC factsheet and AUM disclosures | Monthly |
| Scheme and benchmark Risk-o-meter | Mandate risk and risk drift | AMFI/AMC monthly disclosure | Monthly |
| Portfolio holdings and sector/issuer weights | Concentration, style drift and credit exposure | AMC/AMFI monthly portfolio files | Monthly |
| Fund manager assignments and tenure | Stewardship continuity | Scheme Summary Documents/factsheets | Monthly/change-driven |
| Portfolio turnover | Trading stability and cost context | Factsheets/Scheme Summary Documents | Monthly |
| Exit load and lock-in | Goal-fit liquidity rules | Scheme Summary Documents | Monthly/change-driven |
| Debt duration, credit ratings and PRC | Debt-specific risk score | Portfolio disclosure and Scheme Summary Documents | Monthly |
| Tracking error/difference | Primary quality measures for passive funds | AMC/AMFI disclosures | Daily/monthly |
| Small/mid-cap stress-test and liquidity data | Redemption/liquidity risk | AMC regulatory disclosures | Monthly |
| Dated 91-day T-bill yield | Time-consistent Sharpe, Sortino and alpha | RBI DBIE/auction data | Weekly/monthly |
| Longer NAV and benchmark history | Robust 3Y/5Y rolling and multi-cycle evidence | AMFI/MFAPI plus official TRI providers | One-time backfill, then daily |

## Score design

Scores are 0–100 peer percentiles, winsorized inside a canonical category. Direct and Regular plans remain separate. IDCW is excluded from NAV-only performance scoring.

### Active equity

- 30% consistency: rolling returns, benchmark beat frequency, rolling excess.
- 25% downside/risk: Sortino, drawdown, downside capture, standard deviation.
- 20% benchmark-adjusted performance: alpha and risk-adjusted excess.
- 15% cost: TER and cost trend.
- 10% portfolio/stewardship: concentration, style drift, turnover and manager continuity.

### Passive funds and ETFs

- 40% tracking difference/error.
- 25% TER.
- 20% AUM and liquidity.
- 15% operational consistency and benchmark fit.

### Debt funds

- 25% downside and return stability.
- 25% credit quality and issuer concentration.
- 20% duration/PRC alignment.
- 15% TER.
- 15% liquidity, AUM and manager continuity.

### Hybrid funds

- 30% consistency against the declared blended benchmark.
- 25% downside/risk.
- 20% allocation stability.
- 15% TER.
- 10% portfolio and manager continuity.

## Eligibility and safeguards

- Require Growth option, a canonical peer category, and at least 36 aligned monthly returns for a full quantitative score.
- Require an official effective-dated benchmark before publishing alpha, beta, capture or beat-frequency components as verified.
- Require at least 10 eligible peers in a cohort.
- Withhold the overall score if required component coverage is below 70%; show the missing fields instead.
- Mark disclosures stale after their expected publication window and stop score refresh when critical inputs are stale.
- Do not compare score numbers across asset classes or categories.
- Preserve each score version and every input as-of date so historical scores are reproducible.

## Delivery phases

### 1. Identity and taxonomy

Normalize scheme, plan, option, ISIN, category, active/passive status, inception, merger and closure history. Link duplicate Direct/Regular/Growth records to a common portfolio identity without deleting NAV history.

### 2. Disclosure ingestion

Reuse the existing raw archive and `disclosures` table. Add idempotent loaders for AMFI TER, Scheme Summary XML/XLS, monthly factsheets, portfolio files, Risk-o-meter, AUM, manager tenure, exit load and category-specific fields. Load the latest month first, then backfill 36 months.

### 3. Verified market references

Replace category proxies with effective-dated official scheme benchmark mappings. Load the corresponding TRI histories and RBI 91-day T-bill series. Keep the category proxy visible only as a fallback and never label it official.

### 4. Feature calculation

Materialize versioned monthly features: rolling return distributions, beat frequency, alpha, beta, Sharpe, Sortino, volatility, drawdown, capture ratios, TER trend, AUM trend, concentration, turnover, style drift, manager tenure, tracking metrics, and debt-specific measures.

### 5. Score engine

Calculate category-specific percentiles and component scores. Write immutable rows to the existing `scores` table with methodology version, as-of date, coverage and component JSON. A rerun for the same version/date must be deterministic.

### 6. UI release

Replace “Needs disclosures” with score, coverage and freshness. Fund Details shows component contributions, cohort size, missing inputs, methodology version and source dates. Enable score sorting only within a selected comparable category.

### 7. Validation and rollout

Pilot Small Cap, Flexi Cap, Index/ETF and one Debt category. Reconcile at least 20 funds per pilot against official factsheets, test stale/missing data, and publish only after component values and ranks are reproducible. Expand category by category after validation.

## Loading order

1. Canonical identity and latest Scheme Summary Documents.
2. Latest TER, AUM, Risk-o-meter, manager and portfolio disclosures.
3. Official benchmark mappings and TRI histories.
4. RBI risk-free history.
5. Thirty-six months of TER/AUM/portfolio history.
6. Ten years of NAV/TRI history where available for stronger rolling evidence.
7. Category-specific stress, tracking and debt-risk disclosures.

This order produces reviewable coverage quickly while preventing incomplete funds from receiving artificially high scores.
