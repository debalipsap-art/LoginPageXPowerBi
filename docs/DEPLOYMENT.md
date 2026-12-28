# Deployment and rollback

Choose the target according to the purpose. The repository defines local Flask and container startup. Cloud settings and release approvals are external.

```mermaid
flowchart TB
    subgraph Local
        L[Browser] -->|5178| F[Development Flask]
        F --> P[(Local or configured PostgreSQL)]
        L -->|8080| W[Compose website]
        W --> D[(Compose PostgreSQL)]
    end
    subgraph Proposed cloud
        U[HTTPS client] --> R[Render web service]
        R --> C[(Managed PostgreSQL)]
    end
```

## Proposed release checklist

- [ ] Identify the candidate and previous known-good revision. Check both [CI jobs](CICD.md) against the candidate.
- [ ] Review the included CSV, data rights, access model and secrets. Confirm a recoverable backup and schema compatibility.
- [ ] Rehearse startup on staging with separate settings. Confirm `app:app` imports and listens on the assigned port.
- [ ] With release authorization follow the [Render plan](RENDER_DEPLOYMENT.md). Record the deployed revision and time.
- [ ] Verify anonymous redirects, authorized report totals and logout with an approved test account. Check error logs privately.

## Rollback decision

If startup repeatedly fails, access controls regress or figures differ unexpectedly, stop promotion. Restore the previously verified image or revision through the host's release controls. Verify both anonymous and signed-in requests again. Code rollback leaves database writes intact. Escalate incompatible schema or data changes to the database owner before any restore.

[Handover](HANDOVER.md)

[Documentation index](INDEX.md)
