# Technology stack

The application combines a server-rendered portal with client-side charts. The [dependency manifest](../requirements.txt) lists six direct Python dependencies.

| Component | Declared version | Responsibility |
|---|---|---|
| Flask | 3.1.3 | Routes, sessions, forms and Jinja templates |
| psycopg with binary extra | 3.3.10 | PostgreSQL connections and parameterized SQL |
| python-dotenv | 1.2.2 | Local configuration at import |
| pandas | >=2.2.3, <4 | CSV parsing, grouping and distinct counts |
| plotly | >=6, <8 | Supplies browser library via `get_plotlyjs` |
| Gunicorn | Unpinned | Linux container WSGI server |

Werkzeug provides hashing and Jinja renders HTML through Flask's dependency tree. CSS and JavaScript run directly in the browser. No frontend package installation is defined.

## Runtime differences

The Dockerfile uses Python 3.13 slim. Flask CI selects 3.13. PostgreSQL 16 runs in Compose and Docker CI, 17 in Flask CI and the Windows helper defaults to 19. Check installed versions with `python -m pip list` in the project environment. A version range allows different results on rebuild. Consider locking tested dependencies and verifying Gunicorn flag support.

[Build details](DOCKER.md) · [Local installation](INSTALLATION.md)

[Documentation index](INDEX.md)
