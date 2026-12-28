# Troubleshooting by symptom

Identify the running mode and revision first. Keep full exception output, logs and settings private. Start with the earliest failure.

| Symptom | Likely cause | Next check |
|---|---|---|
| Missing Python module | Different interpreter | Run `python -m pip check` and reinstall through the active interpreter |
| Helper cannot find executable | Wrong PostgreSQL tools path | Confirm `PG_BIN` points to the matching bin directory |
| Helper reports existing settings | Fresh cluster creation deliberately stopped | Use [existing database setup](LOCAL_SETUP.md) |
| Startup KeyError | Required setting absent | Check variable names in [configuration](ENVIRONMENT_VARIABLES.md) |
| Connection refused | Wrong network or stopped database | Check helper status or Compose service health. Inside Compose use service DNS. |
| Permission denied on schema | Startup table creation failed | Ask database owner to review schema rights |
| Login POST gives 400 | Stale form or blocked cookies | Reload the form at the same origin and retry |
| Report returns 401 | Missing session or deleted account | Sign in again |
| Report returns 400 | Unknown filter value | Reset and use exact menu values |
| Blank charts | Bundle or JSON request failed | Inspect status of `/charts.js` and `/report-data` without sharing headers |
| Unexpected totals | Filters, changed CSV or cached process | Reset, compare [reference figures](DATA_ANALYSIS.md), restart or rebuild after approved changes |
| Compose authentication fails after rotation | Existing volume retains old role settings | Coordinate database and service changes without removing the volume |
| Gunicorn exits | Unsupported flag or import failure | Check image version and first worker error |

For escalation include revision, mode, sanitized error class, route and timestamp. Follow [handover](HANDOVER.md).

[Documentation index](INDEX.md)
