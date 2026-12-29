import os
import re
import secrets

import psycopg
from dotenv import load_dotenv
from flask import Flask, abort, flash, redirect, render_template, request, session
from werkzeug.security import check_password_hash, generate_password_hash

load_dotenv()
ENVIRONMENT_LABELS = {
    "local": "LOCAL",
    "development": "DEV",
    "staging": "STAGE",
    "production": "PROD",
}


def read_environment():
    value = os.getenv("APP_ENV", "local").strip().lower()
    return value if value in ENVIRONMENT_LABELS else "local"


app = Flask(__name__)
app.config["APP_ENV"] = read_environment()
app.config.update(SESSION_COOKIE_NAME="summit_session", SECRET_KEY=os.environ["SECRET_KEY"], SESSION_COOKIE_SAMESITE="Lax",
                  MAX_CONTENT_LENGTH=16384)
database = os.environ["DATABASE_URL"]
from analytics_summit import metrics, report_script

with psycopg.connect(database) as db:
    db.execute("""CREATE TABLE IF NOT EXISTS portal_users (
        id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
        username varchar(60) NOT NULL, email varchar(254) UNIQUE NOT NULL,
        password_hash text NOT NULL)""")


@app.context_processor
def environment_context():
    environment = app.config["APP_ENV"]
    return dict(app_env=environment, environment_label=ENVIRONMENT_LABELS[environment])


@app.before_request
def csrf():
    if request.method == "POST" and (
        not session.get("token") or request.form.get("token") != session["token"]
    ):
        abort(400)
    session.setdefault("token", secrets.token_urlsafe())


@app.after_request
def prevent_cache(response):
    response.headers["Cache-Control"] = "no-store"
    return response


@app.route("/register", methods=["GET", "POST"])
@app.route("/", methods=["GET", "POST"])
def account():
    if "uid" in session:
        return redirect("/welcome")
    registering = request.path == "/register"
    error = None
    if request.method == "POST":
        name = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if len(email) > 254 or not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            error = "Enter a valid email address."
        elif registering:
            if not 1 <= len(name) <= 60:
                error = "Enter a username of up to 60 characters."
            elif not (8 <= len(password) <= 128 and any(c.isalpha() for c in password)
                      and any(c.isdigit() for c in password)):
                error = "Use 8 to 128 characters including a letter and a number."
            elif password != request.form.get("confirm"):
                error = "Passwords do not match."
            else:
                with psycopg.connect(database) as db:
                    created = db.execute("""INSERT INTO portal_users
                        (username,email,password_hash) VALUES (%s,%s,%s)
                        ON CONFLICT (email) DO NOTHING RETURNING id""",
                        (name, email, generate_password_hash(password))).fetchone()
                if created:
                    flash("Account created. Sign in to continue.")
                    return redirect("/")
                error = "This email is already registered."
        else:
            with psycopg.connect(database) as db:
                user = db.execute("SELECT id,password_hash FROM portal_users WHERE email=%s",
                                  (email,)).fetchone()
            if user and check_password_hash(user[1], password):
                session.clear()
                session["uid"] = user[0]
                return redirect("/welcome")
            error = "Incorrect email or password."
    return render_template("portal.html", register=registering, error=error)


@app.get("/welcome")
@app.get("/dashboard", endpoint="dashboard")
def welcome():
    if "uid" not in session:
        return redirect("/")
    with psycopg.connect(database) as db:
        user = db.execute("SELECT username FROM portal_users WHERE id=%s",
                          (session["uid"],)).fetchone()
    if not user:
        session.clear()
        return redirect("/")
    template = "superstore.html" if request.endpoint == "dashboard" else "welcome.html"
    return render_template(template, username=user[0])


@app.get("/report-data")
def report_data():
    if "uid" not in session:
        abort(401)
    with psycopg.connect(database) as db:
        if not db.execute("SELECT 1 FROM portal_users WHERE id=%s", (session["uid"],)).fetchone():
            session.clear()
            abort(401)
    try:
        return metrics(*(request.args.get(k, "") for k in ("year", "region", "category")))
    except ValueError:
        abort(400)


@app.get("/charts.js")
def charts():
    from flask import Response
    return Response(report_script(), mimetype="application/javascript")


@app.post("/logout")
def logout():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(port=5178)
