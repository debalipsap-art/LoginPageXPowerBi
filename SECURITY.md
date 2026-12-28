# Security reporting and scope

Summit is a sample-data portal with open registration. No supported-version policy or dedicated security mailbox is documented. Include the affected revision from `git rev-parse --short HEAD` when reporting.

## Report privately

1. Use the repository's private vulnerability reporting option if enabled. Otherwise ask the owner for a private contact without posting technical details publicly.
2. Supply the affected route, expected behavior, impact and minimal reproduction using synthetic data in an isolated environment.
3. Omit credentials, session material, database addresses, account records and raw logs. Coordinate disclosure with the maintainer.

## Maintainer response

Acknowledge privately, identify affected revisions, contain exposure and rotate compromised material through the responsible service. Check access logs with restricted visibility. Reproduce safely, add a regression check and verify remediation before publishing a sanitized advisory. Track outstanding actions with an owner.

Read the [control review](docs/SECURITY_GUIDE.md) before considering sensitive data.
