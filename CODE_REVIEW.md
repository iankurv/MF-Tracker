# Review and sync verification — 14 October 2026

The original provisional Research Score is the only active calculation. Candidate
scoring and historical-validation workflows have been removed. The score,
research-metrics and benchmark-reader modules match commit `b69a67e` exactly.

## Fixes retained

- Bootstrap checkpoint reads recover after a temporary database failure; completed
  setup jobs stop rather than being checked forever.
- Daily TER runs re-fetch the available month for every recognized plan/option,
  including IDCW. Previously a disclosure earlier in the month could prevent the
  daily job from picking up changed expenses. Manual scoped/cache options remain.
- NAV imports update their derived metrics; original scores are recalculated when
  upstream jobs complete. Monthly holdings and queued AMC audits remain scheduled.
- Data Health distinguishes automatic jobs, completed setup and manual tools. A
  live heartbeat alone no longer implies an active download.
- Fund details show the latest published NAV and dated expense ratio.
- The web proxy re-resolves the API address after container replacement.
- Duplicate Compose audit service removed; standalone jobs use `sync audit`.

## Verification

- 89 backend unit tests passed.
- Three additional PostgreSQL integration tests passed in a disposable database:
  job locking/release, NAV ingestion and metric refresh, and within-month TER
  replacement with the previous observation preserved. The test database was removed.
- 21 frontend tests passed.
- Backend image built; web proxy configuration and whitespace checks passed.
- Live job registry contains seven automatic jobs, two setup jobs and two manual
  tools. NAV, benchmarks, costs and provisional scores last succeeded on 14 October.
- All 54 previously queued AMC audits retain their maintenance schedule. The newer
  Monarch AMC is covered by universe NAV/TER jobs but has no selected AMC audit.
- Existing source gaps remain visible: two NAV-history retries and incomplete AMC
  portfolio imports. Successful scheduling does not imply full source coverage.

The inactive 472 MB validation evidence archive and rollback backups stay local
and are excluded from Git. Existing tracked AMC audit reports are retained.

Not checked: a fresh live download from every AMC, public hosting/security, or
multi-user load. Unsupported source data and provisional scores remain explicit.
