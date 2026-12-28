# Application architecture

Summit is one Flask application. Its two data sources have different lifecycles. Account writes persist in PostgreSQL while report changes require loading a new file into the application process.

```mermaid
flowchart LR
    B[Browser] -->|HTTP| W[Flask routes]
    W -->|SQL| P[(PostgreSQL accounts)]
    W --> T[Jinja templates]
    T -->|HTML and inline JS| B
    W -->|metrics| A[Pandas in memory]
    C[Superstore CSV] -->|startup| A
    W -->|charts.js| J[Plotly bundle]
    J --> B
    A -->|aggregate JSON via Flask| B
```

## Trace one request

1. `app.py` loads settings, imports analytics and ensures the account table exists. Startup depends on both data sources.
2. `welcome()` checks the signed session and resolves the username before rendering the dashboard.
3. The browser loads the Plotly library and requests aggregates. `report_data()` rechecks identity even when a metric result is cached.
4. `update()` renders the selected tab. A filter change requests a new aggregate set.

The CSV contains customer identifiers unrelated to portal accounts. There is no per-account dataset partition. See [system design](SYSTEM_DESIGN.md) and [database model](DATABASE.md).

[Documentation index](INDEX.md)
