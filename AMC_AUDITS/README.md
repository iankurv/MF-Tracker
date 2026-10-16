# Sequential fund-house audit

The `audit` job in the shared `sync` Docker service walks the fund houses currently represented by active records, one house at a time. It starts with Quant and 360 ONE, then uses alphabetical order. Recent completed audits, including Invesco and Bandhan, are retained as checkpoints.

`batch_status.json` identifies the current house, completed houses and unexpected failures. Each normalized fund-house directory contains `audit.json` with per-record evidence and `REPORT.md` with before/after coverage, source errors and calculation gaps. A finished audit pass does not mean every data gap is resolved.

The initial pass requests 12 published portfolio months where the provider supports historical downloads. Some sources currently expose only their latest file; the report's actual dates and snapshot counts are authoritative. Existing snapshots are retained. Daily NAV refresh and the research sync run independently. Maintenance writes refreshed per-house reports to this folder. The worker retries explicitly queued houses after one day for sync errors/backlogs or after 25 days otherwise, revisiting two portfolio months.

NAV requests share the existing provider cooldown. The batch checks up to five stale or missing histories per house per pass and maintenance run, then queues the rest for maintenance. Short inception histories, matured schemes, unavailable disclosures, unverified official benchmark series and unsupported score components are reported; values are never fabricated.

The Python service makes no model/assistant API calls and therefore consumes no assistant tokens. It still needs Docker, the computer and internet to remain running. The persistent worker restarts on failure; a manual batch can be resumed with the command below, skipping recent successful houses. New source-specific code fixes still require development.

To start or resume a manual batch: `docker compose run --rm --no-deps sync audit --all --sync --queue --resume --output-dir /reports`.
Inspect its terminal output and `batch_status.json`. Normal NAV sync remains a separate `worker` service; shared locks prevent conflicting maintenance.

Per-house `audit.json`, `REPORT.md`, and `batch_status.json` files are generated runtime outputs, kept locally and ignored by Git. They are not deployment inputs. The database retains raw audit evidence and job checkpoints used for resuming; maintenance regenerates these reports. Keep the database and desired local reports in deployment backups. Curated documentation in this folder remains versioned.

Canara Robeco uses its public digital factsheets for full equity holdings, source sectors, source market-cap labels and dated metadata. Unambiguous company names are resolved against the official AMFI ISIN list; unresolved identities remain explicit. Axis digital factsheets provide metadata, not full holdings: their portfolio tables are images. Bajaj Finserv and Bank of India use their websites' public download selectors.

Tata, Motilal Oswal and Zerodha saved disclosures were reprocessed after fixing headings, dates and subtotal/hedge handling. Source documents and previous snapshots are retained. Coverage counts include plan/option variants and do not imply unique investment portfolios or complete research scores.
