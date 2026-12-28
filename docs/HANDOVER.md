# Developer and operations handover

Start from the [status snapshot](PROJECT_STATUS.md). The reviewed revision is `7ad6eae`. Verify your own revision before relying on these instructions.

## 1. Establish ownership

Obtain repository access, a private channel for configuration, the database contact and authorized hosting access. Confirm who approves releases, restores and data use. Request access through the responsible owner. Never pass settings in documentation or tickets.

## 2. Reproduce locally

1. Run `git status --short` and `git log -1 --oneline`. Review [repository layout](PROJECT_STRUCTURE.md) and [architecture](ARCHITECTURE.md).
2. Use [installation](INSTALLATION.md) and [local setup](LOCAL_SETUP.md) for native editing, or [Compose](DOCKER_COMPOSE.md) for packaged execution. Keep development and test databases separate.
3. Register a synthetic account. Sign in, check the personalized welcome and open the report. Compare both [reference selections](DATA_ANALYSIS.md). Sign out.
4. Run the [isolated integration test](TESTING.md) with a fresh database. Record the revision, Python and PostgreSQL versions and result. Check the browser separately.

## 3. Maintain the system

| Change | Review together |
|---|---|
| Form or greeting | Flask handlers, template labels, session checks and literal flow assertions |
| Report or dataset | CSV columns, metrics, filters, cache scope, API and expected totals |
| Database | Startup SQL, role permissions, backup and migration plan |
| Packaging | Requirements, Docker copy rules, user, port, Gunicorn options and CI logs |

## 4. Release and support

Review [both workflows](CICD.md), obtain approval and follow [deployment](DEPLOYMENT.md) and the [Render plan](RENDER_DEPLOYMENT.md). Confirm the actual service configuration and previous release before changing anything. Record post-release checks and rollback outcome. Use [troubleshooting](TROUBLESHOOTING.md) for first response and [security reporting](../SECURITY.md) for suspected exposure.

## Acceptance checklist

- [ ] Incoming developer can start and stop the application and explain each data store.
- [ ] Incoming operator can locate protected settings and backups without exposing them.
- [ ] Team can reproduce the flow test and identify the deployed revision or document missing access.
- [ ] Remaining [tasks](TASKS.md) have named owners in the team's tracking system.

[Documentation index](INDEX.md)
