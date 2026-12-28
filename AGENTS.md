# Instructions for coding agents

Work from the repository root. Read [architecture](docs/ARCHITECTURE.md), the affected files and `git status --short` before editing. Preserve unrelated changes. Treat `SETUP.txt` as historical packaging guidance.

## Boundaries

- Keep request handling in `app.py`, calculations in `analytics_summit.py` and browser behavior in `templates/`. Follow existing four-space Python indentation, snake_case functions, Jinja escaping and plain JavaScript. Keep chart labels aligned with JSON keys.
- Never inspect or print private environment files, cookies, credentials or database contents. Do not include private values in prompts, fixtures or build layers. Keep SQL parameterized and POST checks intact.
- Importing `app.py` connects and executes DDL. Use only disposable databases for tests. Obtain explicit approval for destructive schema, cluster or volume operations. Changing the startup DDL does not migrate existing tables.
- For container changes preserve the copy allowlist, numeric user, port binding and database readiness check. Check the image independently from Compose.

## Before handoff

1. Run the [appropriate checks](docs/TESTING.md). For UI changes verify filters, narrow screens and sign-out. For access changes verify HTML redirects and JSON 401 responses.
2. Review the diff for secrets and unrelated edits. Update linked contracts and examples if behavior changed.
3. Report checks, skipped steps and residual risks. Leave commits, pushes and deployments to an authorized release decision.
