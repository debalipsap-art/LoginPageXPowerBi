# Architecture decision notes

These notes reconstruct trade-offs from source. Rationale is an engineering interpretation. No formal historical approval is implied.

| Observed choice | Likely benefit | Cost or trigger to revisit |
|---|---|---|
| Flask routes and Jinja views in one service | One deployable unit and same-origin requests | Revisit if independent clients require a versioned API |
| PostgreSQL for accounts | Durable identity and uniqueness enforced on concurrent inserts | Startup requires database availability and DDL permissions |
| CSV loaded into Pandas | Repeatable sample with simple calculations | Refresh requires restart. Each process holds a copy. |
| Plotly served by Flask | Browser charts use the installed package | Bundle traffic despite server-side script caching |
| Signed session and repeated user lookup | No separate session store and deleted users lose access | Database work even for cached reports |
| Compose health dependency | Reduces startup races | Readiness does not validate app permissions |
| Gunicorn control socket disabled | Addresses container permission issue recorded in `7ad6eae` | Verify flag compatibility on rebuild |

## When changing a decision

Record the problem, options evaluated, evidence, security effect, rollback approach and approving owner. For example, switching from a fixed CSV to tenant data would require revisiting packaging, cache keys and authorization together.

[Runtime design](SYSTEM_DESIGN.md) · [Change history](../CHANGELOG.md)

[Documentation index](INDEX.md)
