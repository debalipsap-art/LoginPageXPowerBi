# Runtime design and failure boundaries

Use this guide to assess changes to concurrency, caching or data freshness.

| State | Location | Lifetime and implications |
|---|---|---|
| Account identity | PostgreSQL | Persists independently of Flask. Each protected request checks existence. |
| User ID and form token | Signed browser session | Clearing the session removes the current browser's state. A consistent signing key is necessary across instances. |
| Source rows | Module-level `df` | Read once per importing process. Replace the file and restart every process to refresh. |
| Aggregates | `metrics` LRU cache | Up to 100 argument combinations per process. User identity is absent from the key. |
| Script | `report_script` LRU cache | One bundle per process. Responses still receive `no-store`. |
| Selections | JavaScript variables and controls | Reset or reload changes state. No saved preference table. |

## Capacity and failure modes

The current UI offers 5 year choices, 5 region choices and 4 category choices including unrestricted values. That makes 100 combinations. More dimensions can cause eviction. Each Gunicorn worker would have its own memory footprint. The image starts one worker with two threads. Each database operation uses a connection context without an explicit pool.

A database outage can prevent login and cached report access. Missing CSV data can prevent even the portal from starting. Before scaling, measure cold start, process memory and concurrent request latency. If adding access scopes, authorize before aggregation and include scope in cache keys.

[Architecture](ARCHITECTURE.md) · [Operational checks](ADMIN_GUIDE.md)

[Documentation index](INDEX.md)
