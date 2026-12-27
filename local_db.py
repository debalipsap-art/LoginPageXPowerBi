import os
import secrets
import subprocess
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parent
os.chdir(root)
bin_dir = Path(os.getenv("PG_BIN", r"C:\Program Files\PostgreSQL\19\bin"))
data = root / ".pgdata"
env = root / ".env"

def run(name, *args, check=True):
    return subprocess.run([bin_dir / (name + ".exe"), *args], check=check)

if not data.exists():
    if env.exists():
        raise SystemExit("Existing .env found. Run python app.py to use your configured database.")
    password = secrets.token_urlsafe(32)
    with tempfile.TemporaryDirectory() as folder:
        pw = Path(folder) / "pw"
        pw.write_text(password + "\n")
        run("initdb", "-D", data, "-U", "portal", "--auth=scram-sha-256",
            "--pwfile", pw, "-E", "UTF8", "--locale=C")
    env.write_text(f"DATABASE_URL=postgresql://portal:{password}@127.0.0.1:55439/postgres\n"
                   f"SECRET_KEY={secrets.token_hex(32)}\nPOWERBI_URL=\n")
if run("pg_ctl", "-D", data, "status", check=False).returncode:
    run("pg_ctl", "-D", data, "-l", data / "server.log",
        "-o", "-p 55439 -h 127.0.0.1", "start")
