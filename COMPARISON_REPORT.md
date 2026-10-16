# Compare Funds research report

Select two to four funds in Fund Explorer, open Compare Funds, choose a chart
period, and select Generate report below the comparison. Changing funds or the
period clears the report. Every request reads current server-side fund details;
the browser supplies only scheme IDs and report options.

The database report works without an AI key. It shows exact weighted component
contributions, comparable score differences, observed performance trade-offs,
expense ratios, rolling consistency, holdings concentration and portfolio overlap.
Dates, missing inputs and provisional benchmark limitations remain visible.
Score comparisons require matching cohort, family, model, date and weights,
current NAV/score dates and component totals that reconcile to the stored score.
Missing score components are explicitly unavailable, not negative performance.
Overlap is withheld for invalid, stale or different-month holdings.

## Optional OpenAI commentary

Add `OPENAI_API_KEY` to the project `.env` locally; never commit or paste the key
into chat. `OPENAI_MODEL` defaults to `gpt-5-mini` and can be changed to a compatible
Responses model. Recreate the API container to load the settings:

```sh
docker compose up -d --no-deps --force-recreate api
```

Only the API receives the key. The browser displays whether AI is configured.
Include AI commentary and Allow web search when needed are separate controls.
Requests send compact public fund evidence to OpenAI; no portfolio-client records,
credentials or full NAV history are included. Calls use Responses with `store:false`.
API/model and optional search usage are billed to the configured OpenAI account.
No AI call is made by sync jobs, opening Compare Funds, or changing chart periods.

The AI explains conditional suitability and trade-offs without modifying scores,
ranking across incompatible cohorts, or promising future returns. Web search,
when enabled, can supply missing qualitative context, and citations render inline.
Web facts must not replace database numbers. Source text is untrusted, not instructions.

Requests have a 110-second provider timeout, bounded output and at most two tool
calls. One generation is allowed at a time per API process, with 30 seconds between
new attempts. Up to 16 responses are cached for ten minutes, keyed by evidence,
model and web setting. The cache is in memory and is invalidated by changed data.
Errors or absent credentials leave the database report usable and clearly labelled.

This is a local single-user implementation. Before public deployment, put the API
behind authentication, configure provider spending limits and enforce shared
request limits if running multiple API processes. Never expose an unauthenticated
paid generation endpoint publicly.

## Verification

104 backend tests and 24 frontend tests passed. Provider success, failure,
citations, opt-in search and cache invalidation were tested with mocked responses;
no live paid OpenAI request was made because no API key is configured. Three
opt-in PostgreSQL tests were skipped in this pass; the feature has no schema or
financial-data writes. Existing provisional scoring is unchanged.

Official API references:
- https://developers.openai.com/api/docs/guides/tools-web-search
- https://developers.openai.com/api/docs/models/gpt-5-mini

## Gemini free-tier configuration — 15 October 2026

Set `AI_PROVIDER=gemini`, `GEMINI_MODEL=gemini-3.8-flash` and `GEMINI_API_KEY`
in the ignored local `.env` file. Only the API receives the key. Use a Google
AI Studio project explicitly shown as Free tier, without linking Cloud Billing.
The API cannot independently enforce a project's billing tier: do not enable
billing on that project if you require free-only usage.

Gemini commentary uses the same trusted database evidence and report safeguards.
It sends no search tools; the web-search control is disabled for this provider.
Free-tier quota exhaustion or provider errors keep the data-only report available;
there is no automatic fallback to a paid provider. Google's unpaid-service terms
allow submitted content to be used for product improvement. Only public fund
research data is sent; do not add personal client data to these prompts.

109 backend tests and 24 frontend tests passed after adding Gemini; provider calls
in those tests are mocked. Three opt-in PostgreSQL tests were skipped.

References: https://ai.google.dev/gemini-api/docs/pricing and
https://ai.google.dev/api/generate-content .

Live verification succeeded on 15 October: Google AI Studio showed the selected
project as Free tier, and a three-year two-fund report returned Gemini commentary.
The configured key is stored only in ignored `.env` with mode 0600 and the API
container environment. The sync worker remained active. No billing was enabled
and no new API key was created; the existing project key was reused.

## Free web context for Gemini — 15 October 2026

Google advertises free grounding for Gemini 2.5 Flash/Flash-Lite, but live requests
on this account returned HTTP 404: the models are unavailable to new users. Public
HTML search was blocked by a bot challenge, and a public RSS search feed returned
irrelevant results; neither is used as evidence.

A separate Tavily free-plan connection is ready. Set `TAVILY_API_KEY` in ignored
`.env`, keep the Tavily Researcher plan and pay-as-you-go disabled, and recreate
the API container. Web-search controls become available only when this key exists.
No account signup, terms acceptance or billing changes were performed by this fix.
Tavily currently includes 1,000 free monthly credits; each basic search uses one.
The application requests at most one basic search per selected fund (up to four),
with bounded snippets and no automatic parameter upgrades or paid-provider fallback.

Only public selected fund names are sent to Tavily. Search snippets are untrusted
qualitative context, distinct from the numeric database evidence. Known [web:N]
markers become clickable citations; source URLs and retrieval dates are displayed.
If search fails, Gemini can still explain database evidence and a visible notice
states that web context was unavailable. Searches and their evidence share the
existing ten-minute report cache. Provider quotas govern the free account limits.

113 backend tests passed; three optional PostgreSQL tests skipped. New tests cover
bounded basic requests, unsafe URL rejection, citation binding and quota failure.
Live Tavily authentication and search succeeded with the user's configured key.

References: https://docs.tavily.com/documentation/api-credits and
https://docs.tavily.com/documentation/api-reference/endpoint/search .


## Provider capacity fix — 15 October 2026

Gemini 3.8 Flash returned HTTP 503 UNAVAILABLE even for a minimal prompt.
Switched the configured model and deployment defaults to Gemini 3.5 Flash-Lite,
with low thinking for Gemini 3 models. Truncated responses remain unpublished.
Provider failures now distinguish capacity, quota, credentials and model access
without returning raw provider errors or credentials.

Live two-fund, three-year comparison returned ready with 2,050 characters of AI
commentary and six Tavily sources. This report emitted no inline citation markers;
source retrieval alone does not establish that a particular claim used the web.
114 backend tests passed; three optional PostgreSQL tests skipped. API and database
are healthy, web and existing sync worker remain running. Only API was recreated.

## Structured comparison layout — 15 October 2026

Reports now open with indicator cards for provisional score, TER, shared-period
CAGR and drawdown. Each fund has explicit relative pros and cons against named
selected peers, with metric dates, component attribution and evidence gaps in
expandable details. Stale/missing TER is excluded from cost advantages, ties are
labelled and incompatible score cohorts have no overall ranking. Scores and
financial data are unchanged.

AI instructions request a consolidated comparison, highlighted indicators,
score drivers, pros/cons/conditional suitability for every fund, and prioritised
verification items. A small escaped-text renderer supports headings, lists and
bold text while retaining Unicode citation offsets. Raw HTML is never rendered.
The prompt participates in the cache key, so a prompt change invalidates old reports.
Both OpenAI and Gemini use this layout; provider/search settings are preserved.

Validation: 30 frontend tests passed, including malformed headings, safe citations,
missing/stale/future data, ties and comparative directions. The backend suite ran
117 tests successfully, with 3 optional database tests skipped. A live Gemini
three-fund report generated successfully without web search. Live verification
exposed occasional inaccurate AI wording; the prompt now clarifies component
orientation and rate/percentile distinctions, and the UI explicitly directs
readers to verify commentary against the database evidence. AI prose is not a
validated recommendation and is not used to change scores or data.
