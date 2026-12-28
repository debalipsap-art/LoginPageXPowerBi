# Implementation plan

This plan separates reconstructed delivery stages from recommended work. No estimates, owners or approval dates are implied.

## Delivered in source

| Stage | Evidence | Result |
|---|---|---|
| Portal | `3289621` | Local account application and helper |
| Analytics | `42d34f2` | Welcome page, protected report and fixed data |
| Verification | `73acaab`, `04bb6c6` | CI and updated greeting check |
| Hosting preparation | `23b7a6d`, `3b34786`, `7ad6eae` | Gunicorn, Compose, image checks and socket option |

## Proposed next stages

1. **Baseline demonstration.** Confirm data rights and labels. Run the browser matrix and both workflows. Exit when results are attached to one revision.
2. **Access and data readiness.** Define permitted users and dataset scope. Add negative access tests before allowing private data. Exit when cross-scope access is denied in tests.
3. **Operational readiness.** Lock runtime dependencies, introduce versioned schema changes and rehearse restore. Exit when a clean build and rollback are reproducible.
4. **Staging release.** Provision private settings and verify the approved revision in staging. Require a recorded rollback path and owner decision before broader rollout.

Use the [task list](TASKS.md) to record follow-up and [status](PROJECT_STATUS.md) for current evidence.

[Documentation index](INDEX.md)
