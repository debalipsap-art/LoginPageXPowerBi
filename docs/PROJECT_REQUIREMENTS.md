# Project requirements

Use this baseline to decide whether an environment can demonstrate the current application. It derives from the code and workflows. No signed customer acceptance criteria are available here.

| Area | Required for current behavior | Check |
|---|---|---|
| Runtime | Python with installed dependencies or a Linux container runtime | Follow [installation](INSTALLATION.md) |
| Accounts | Reachable PostgreSQL and sufficient schema permissions | Confirm startup and synthetic registration |
| Configuration | Stable signing key and private database settings | Check presence without printing values |
| Analytics | Readable CSV with expected columns and filter vocabulary | Compare [reference figures](DATA_ANALYSIS.md) |
| Browser | Cookies, JavaScript and access to same-origin scripts | Inspect all tabs in [manual checks](TESTING.md) |
| Operations | Separate test database and an approved deployment target for releases | Record environment and revision |

## Readiness boundaries

A local demonstration needs no Render account. Remote workflow evidence requires repository access. A cloud demonstration requires authorized service access. Performance targets, retention rules, accessibility criteria and recovery objectives need product approval before production planning.

See the [PRD](PRD.md) for user goals and [SRS](SRS.md) for measurable behavior.

[Documentation index](INDEX.md)
