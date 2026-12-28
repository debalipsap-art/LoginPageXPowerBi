# Operator guide

Administration takes place through the host, database and repository. The web application has no administrator interface or role. Use an authorized operator account outside Summit for infrastructure work.

## Routine checks

1. Record the running revision, environment and expected dataset. Check service status and recent errors using restricted log access.
2. Request `/` and expect a sign-in page in a fresh browser. Request `/dashboard` and verify a redirect. A working sign-in page alone cannot confirm the database is still reachable.
3. In an approved test environment, sign in and compare [report figures](DATA_ANALYSIS.md). Sign out and check report denial.
4. Check backup age, available storage, PostgreSQL health and failed release history. Define alert thresholds with the service owner.

## Account and data operations

- Handle account requests through an approved identity verification procedure. The application offers no account editing or recovery route. Never retrieve or share hashes for support.
- Review [database metadata](DATABASE.md) before schema work. Use authorized backups with restricted storage. Restore to an isolated target and verify structure and application compatibility before scheduling changes.
- Treat the sample as a release artifact. Review provenance and columns, recompute expected totals and update controls and tests before rebuilding.
- Coordinate secret rotations across processes. Plan for reauthentication after signing key changes.

For incidents, capture sanitized symptoms and time, restrict exposure and follow [security reporting](../SECURITY.md). For releases use [deployment](DEPLOYMENT.md).

[Documentation index](INDEX.md)
