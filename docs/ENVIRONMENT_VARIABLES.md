# Configuration reference

[app.py](../app.py) calls `load_dotenv()` during import. The application then indexes two mandatory environment names. Missing settings can stop startup before routes are available.

| Variable | Consumer | Purpose |
|---|---|---|
| `APP_ENV` | Flask and Compose | Optional display environment, defaults to `local` |
| `DATABASE_URL` | Flask module and test import | Private PostgreSQL connection configuration |
| `SECRET_KEY` | Flask | Stable random signing material shared by instances of one environment |
| `PG_BIN` | Windows helper | Optional PostgreSQL binary directory, defaults to version 19 under Program Files |
| `DOCKER_DB_PASSWORD` | Compose interpolation | Required database initialization and website connection input |
| `DOCKER_SECRET_KEY` | Compose interpolation | Required value mapped to the website signing setting |
| `POSTGRES_USER`, `POSTGRES_DB`, `POSTGRES_PASSWORD` | PostgreSQL container | Initialization settings supplied by Compose |
| `PORT` | Image command | Defaults to 10000. Standalone Flask uses 5178 directly. |
| `PYTHONDONTWRITEBYTECODE`, `PYTHONUNBUFFERED` | Image Python runtime | Suppress bytecode files and flush output promptly |

## Environment badge

Set `APP_ENV` before starting Flask. Login, registration, welcome and dashboard
show the same badge through a shared Jinja context processor.

| APP_ENV | Badge | Colour |
|---|---|---|
| `local` | LOCAL | Grey |
| `development` | DEV | Green |
| `staging` | STAGE | Orange |
| `production` | PROD | Blue |

Whitespace and case are normalized. Missing, blank and unknown values show LOCAL.
Verify the badge after deployment because a typo can mislabel a service.
This setting does not select a database, change session settings or enable debug.

In PowerShell use `$env:APP_ENV = 'development'` before `python app.py` or
the usual Compose up command. Compose passes the value to the website only.
For standalone Docker add `-e APP_ENV=staging` to the run options.
On Render set the variable separately on each web service and restart it.
GitHub Actions runs all badge cases in the existing test command.

## Set up privately

- For native use, the fresh Windows helper creates `.env`. For a managed database, inject the application settings through the approved secret store. Existing process settings normally take precedence over dotenv defaults.
- For Compose, provision the two Docker variables in `.env.docker` and explicitly select it with `--env-file`. Both use required nonempty interpolation. Use high-entropy URL-safe database material because Compose inserts it into a URI. Do not print expanded Compose configuration.
- In tests inject disposable settings and disable dotenv loading as in [testing](TESTING.md). Avoid reusing development shell values.
- For cloud hosting supply the application variables directly. `POWERBI_URL` is unused by the current implementation.

Keep both local files out of version control, images and support material. Restart processes after changes. See [security guidance](SECURITY_GUIDE.md).

[Documentation index](INDEX.md)
