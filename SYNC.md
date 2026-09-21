# Scheduled sync

On its first start after this release, the worker requests the latest 31 days as one AMFI historical report and imports every valid scheme in that report. This recent bootstrap is idempotent and tracked independently as `bootstrap_1m`; it never marks a scheme's five-year MFAPI history complete. If it fails validation, it is retried on a later worker restart without changing the existing long-history checkpoints.

The fast five-year load then requests contiguous AMFI all-scheme reports of at most 90 days each. Each successful window advances a persisted `bootstrap_5y` cursor, so restarts safely resume and duplicate windows are harmless. After every window is stored, metrics are recalculated and all schemes are marked processed; MFAPI then resumes as the slower gap-repair path.

Fund-specific fetch failures (including timeouts, 404s and server errors without Retry-After) defer only that fund for one hour. Validation failures defer only that fund for 24 hours. Other funds continue at normal request spacing. Provider 429 responses, access blocks (403), and error responses carrying Retry-After still pause that source. AMFI and MFAPI schedules remain independent. Existing unknown provider cooldowns are preserved on restart.

The history request now passes MFAPI's documented startDate/endDate parameters for the five-year-plus-buffer window. Local validation still enforces the cutoff if a provider ignores the parameters. NAV inserts are grouped into batches of 500 rows; the provider request frequency and Retry-After protections remain unchanged. MFAPI documents a single-scheme history endpoint, not a multi-scheme historical batch endpoint. Earlier notes about always receiving full history describe the previous implementation.

Historical imports now insert only NAVs from five calendar years before today's India date, plus a ten-day buffer, inclusive. Existing older database records are preserved. Original MFAPI responses remain archived in full for provenance, so this reduces normalized inserts and processing rather than network download size. Completion means the requested window has been processed; newly imported funds generally cannot support a ten-year comparison.

Daily AMFI refresh and MFAPI backfill run in independent loops with separate HTTP clients, database sessions and persisted provider cooldowns. Long historical requests and MFAPI cooldowns do not block the 23:30 IST AMFI schedule. Each provider still receives at most one request at a time.

The Docker worker is the cron-equivalent scheduler; no macOS crontab is required. The AMFI historical endpoint's legacy format is scheduled to end on 30 September 2026, so its replacement format must be validated before relying on this bootstrap after that date.

Apply the new migration and scheduler:

```sh
docker compose up -d --build
docker compose logs -f worker
```

AMFI current NAV: daily at 23:30 Asia/Kolkata, with an immediate catch-up if a scheduled run was missed. Late publications are picked up by the following successful refresh.

Historical NAV: MFAPI, one scheme every 60–70 seconds, no concurrent requests. Unfetched schemes are processed first; histories older than 30 days are eligible for gap repair. A full first pass across 14,000 schemes takes roughly 10–12 days plus processing time and provider cooldowns.

Provider errors trigger a persisted exponential cooldown, initially 15 minutes, growing to 24 hours. Retry-After in seconds or HTTP-date format is respected even when longer than 24 hours. Cooldowns apply to the whole source, not just the failed fund. PostgreSQL advisory locking prevents two sync workers from overlapping. Completion checkpoints survive restarts.

Keep the Mac awake and Docker running. These limits are conservative application settings, not a guarantee against a provider's unpublished quotas. Do not simultaneously run the legacy app.worker entry point or another importer against the same providers.

The database remains intact when containers are rebuilt. Do not run docker compose down -v unless you intend to erase it.
