# Software requirements specification

The following behavior is traceable to the reviewed source. The check column distinguishes existing assertions from suggested manual checks.

| ID | Behavior | Source | Check |
|---|---|---|---|
| A1 | Normalize email, validate registration and reject duplicate email | `app.py` account | Flow test covers weak input and duplicate |
| A2 | Accept valid credentials, show greeting and protect both pages | `app.py` welcome | Flow test checks redirects and text |
| A3 | Reject tokenless logout with 400 and clear access after valid logout | `app.py` csrf, logout | Flow test |
| R1 | Apply exact year, region and category filters together. Reject unknown values with 400 for authenticated requests | `analytics_summit.py` metrics | Unknown region automated, combinations manual |
| R2 | Render three tabs, three presets and reset | `templates/superstore.html` | Browser check |
| R3 | Return 5,009 distinct orders for the current full sample | `test_flow.py` | Automated |
| O1 | Set no-store and limit request bodies to 16,384 bytes | `app.py` | Inspect headers and configuration |

## Interface and failure constraints

The application depends on PostgreSQL during import and user checks. A stale account must lose access. The report returns 401 for missing identity. No availability target, throughput guarantee or supported browser matrix is defined.

[API contract](API_DOCUMENTATION.md) · [Test procedure](TESTING.md)

[Documentation index](INDEX.md)
