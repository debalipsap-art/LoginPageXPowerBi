# Local setup and shutdown

Complete [installation](INSTALLATION.md) first. Choose one database path and keep test and development instances separate.

## A. Helper-managed Windows cluster

1. Confirm PostgreSQL tools are installed. For another installation set `$env:PG_BIN` to its bin directory in the current PowerShell session.
2. Run `python local_db.py`. On a fresh setup it initializes UTF-8 storage under `.pgdata`, creates private settings and configures SCRAM authentication. It checks server status and starts on loopback port 55439 if needed.
3. If private settings already exist without a cluster, the helper exits to avoid replacing them. Use path B. If storage exists but settings are missing, recover the original configuration through an authorized backup.

## B. Existing database

Provide [required settings](ENVIRONMENT_VARIABLES.md) via private environment injection or a local ignored settings file. Ensure the role can create and use `portal_users`. Skip the helper. Confirm the intended target before startup.

## Run and stop

Run `python app.py`, browse to http://127.0.0.1:5178/ and register a synthetic user. After sign-in verify the welcome link. Ctrl+C stops Flask. To stop the helper's cluster only, use its matching binaries.

```powershell
& 'C:\Program Files\PostgreSQL\19\bin\pg_ctl.exe' -D .pgdata status
& 'C:\Program Files\PostgreSQL\19\bin\pg_ctl.exe' -D .pgdata stop
```

After reboot rerun the helper for path A. If startup fails see [troubleshooting](TROUBLESHOOTING.md).

[Documentation index](INDEX.md)
