# Summit

Run these commands in PowerShell from the project folder.

```powershell
python -m pip install -r requirements.txt
python local_db.py
python app.py
```

Open http://127.0.0.1:5178/ and register. Use Ctrl+C to stop Flask.

The local helper uses PostgreSQL 19 on Windows. Set PG_BIN for another installation. Run the helper again after reboot. Keep .env and .pgdata private. To stop PostgreSQL run:

```powershell
& 'C:\Program Files\PostgreSQL\19\bin\pg_ctl.exe' -D .pgdata stop
```

For an existing database, skip local_db.py and create .env with DATABASE_URL and a random SECRET_KEY. The database user needs permission to create the portal_users table.

Set POWERBI_URL in .env to the shared report URL and restart Flask. Power BI manages report permissions separately.

Run python test_flow.py with the database running. This project uses Flask's local development server.
