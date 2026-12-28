# Security controls and gaps

Use this review before changing the data or exposing the service. It describes source-level controls. It is not a penetration test or certification.

| Area | Implemented | Remaining concern |
|---|---|---|
| Identity | Werkzeug hashing and verification, unique normalized email | Public registration and duplicate feedback reveal account existence |
| Session | Signed cookie, SameSite Lax, clear on login and logout | No explicit Secure flag in application configuration or central session revocation |
| Request handling | Form token on POST, 16 KiB body limit, no-store | No application-level login throttling |
| SQL | Parameterized values and ID checks | Runtime startup performs schema creation |
| Data | Session guard on aggregates | Every registered user can query the same sample. CSV is distributed with code and image. |
| Container | Numeric non-root user and restricted copy list | Dependency ranges and unpinned Gunicorn can change builds |

## Review procedure

1. Keep real business data out of the repository and image. Confirm dataset redistribution rights. Restrict registration and define data permissions before onboarding private data.
2. Verify HTTPS and cookie attributes in the intended environment. Review access logs for sensitive query values before granting log access.
3. Check anonymous page redirects, report denial and missing-token rejection in an isolated environment. Include cache scope in any tenant separation design.
4. For suspected exposure, restrict access, notify the owner privately and coordinate rotation. Changing the signing key invalidates existing signed sessions. Database credential changes require coordinated service updates.

Prioritize explicit access policy, abuse controls, managed migrations and recovery exercises. These are proposals. Follow [private reporting](../SECURITY.md) and [configuration guidance](ENVIRONMENT_VARIABLES.md).

[Documentation index](INDEX.md)
