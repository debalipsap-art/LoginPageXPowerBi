# Installation

Choose a native installation for Python editing or [Compose](DOCKER_COMPOSE.md) for a packaged local demonstration. Run commands from the directory containing `app.py`.

## Native Windows installation

1. Install Python 3.13 and PostgreSQL server tools if absent. A reachable existing PostgreSQL database can replace the local server tools.
2. In PowerShell create an isolated Python environment and install the manifest.

```powershell
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
```

3. Expect Python 3.13.x and no broken requirements. If activation is restricted, invoke `.\.venv\Scripts\python.exe` directly for each Python command.
4. Verify data loading before configuring Flask.

```powershell
python -c "from analytics_summit import metrics; print(metrics()['orders'])"
```

Expect `5009` for this sample. This command exercises analytics without importing Flask. If the CSV is missing, restore it at its tracked path.

Continue with [local setup](LOCAL_SETUP.md). Gunicorn is used in the Linux image. The Windows development entry point is `python app.py`.

[Documentation index](INDEX.md)
