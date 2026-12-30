import os
from unittest.mock import patch
from uuid import uuid4

from app import app, database, psycopg, read_environment


def test_environment():
    client = app.test_client()
    for value, environment, label in [
        (None, "local", "LOCAL"),
        ("local", "local", "LOCAL"),
        ("development", "development", "DEV"),
        ("staging", "staging", "STAGE"),
        ("production", "production", "PROD"),
        (" STAGING ", "staging", "STAGE"),
        ("", "local", "LOCAL"),
        ("unknown", "local", "LOCAL"),
    ]:
        settings = {} if value is None else {"APP_ENV": value}
        with patch.object(os, "environ", settings):
            assert read_environment() == environment
        with patch.dict(app.config, APP_ENV=environment):
            for path in ("/", "/register"):
                page = client.get(path).get_data(as_text=True)
                assert f'class="environment-badge environment-{environment}"' in page
                assert f'>{label}</span>' in page


def test_flow():
    client = app.test_client()
    email = uuid4().hex + "@example.com"
    assert client.get("/welcome").location == "/"
    assert client.get("/dashboard").location == "/"
    assert client.get("/register").status_code == 200
    with client.session_transaction() as session:
        token = session["token"]
    data = dict(token=token, username="Sam", email=email, password="abc123", confirm="abc123")
    assert b"Use 8" in client.post("/register", data=data).data
    data.update(password="example123", confirm="example123")
    try:
        assert client.post("/register", data=data).location == "/"
        assert b"already registered" in client.post("/register", data=data).data
        assert b"Incorrect" in client.post("/", data=dict(data,password="wrong")).data
        assert client.post("/", data=data).location == "/welcome"
        page = client.get("/welcome").data
        badge = f'class="environment-badge environment-{app.config["APP_ENV"]}"'.encode()
        assert badge in page
        assert badge in client.get("/dashboard").data
        assert b"Welcome to Summit, Sam!" in page and b"Open Power BI Dashboard" in page
        assert b'href="/dashboard"' in page and b"report-data" not in page
        assert b"Superstore" in client.get("/dashboard").data
        assert client.get("/report-data").json["orders"] == 5009
        assert client.get("/report-data?region=Unknown").status_code == 400
        assert client.post("/logout").status_code == 400
        with client.session_transaction() as session:
            assert client.post("/logout",data=dict(token=session["token"])).status_code == 302
        assert client.get("/welcome").location == "/"
        assert client.get("/dashboard").location == "/"
        assert client.get("/report-data").status_code == 401
    finally:
        with psycopg.connect(database) as db:
            db.execute("DELETE FROM portal_users WHERE email=%s", (email,))

if __name__ == "__main__":
    test_environment()
    test_flow()
    print("Passed")
