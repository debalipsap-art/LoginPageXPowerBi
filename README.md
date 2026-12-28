# Summit Analytics Dashboard

Summit lets registered users explore Superstore sales, profitability and customer trends for 2014–2017. Flask authenticates users against PostgreSQL. Pandas reads the bundled CSV and Plotly draws three interactive views in the browser.

**Scope** — Anyone can register and see the same aggregates. Use sample data only. The **Open Power BI Dashboard** button opens `/dashboard`. The earlier `POWERBI_URL` instruction is obsolete. This version requires no external report.

## Quick start on Windows

From the project folder in PowerShell with Python 3.13, PostgreSQL 19 and a fresh local setup, run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python local_db.py
python app.py
```

Visit http://127.0.0.1:5178/ and register, sign in and open the dashboard. Expect 5,009 orders with all filters cleared. Stop Flask with Ctrl+C. Run the helper again after reboot. Set `PG_BIN` for a different installation. Stop only the helper-managed server with

```powershell
& 'C:\Program Files\PostgreSQL\19\bin\pg_ctl.exe' -D .pgdata stop
```

Already have a database? Skip the helper. Supply `DATABASE_URL` and a random `SECRET_KEY` privately and grant table creation rights. Keep local settings and database files private. See [local setup](docs/LOCAL_SETUP.md) or [Docker Compose](docs/DOCKER_COMPOSE.md) for the container alternative on port 8080.

## Explore the project

- [Documentation index](docs/INDEX.md) · [User manual](docs/USER_MANUAL.md) · [Demo](docs/DEMO_GUIDE.md)
- [Architecture](docs/ARCHITECTURE.md) · [Testing with an isolated database](docs/TESTING.md) · [Deployment](docs/DEPLOYMENT.md)
- [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changes](CHANGELOG.md) · [Agent instructions](AGENTS.md)
