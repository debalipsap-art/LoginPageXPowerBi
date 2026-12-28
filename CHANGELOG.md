# Change history

This history follows local Git commits. Dates are author dates. Entries describe source changes without implying releases or successful deployments.

## Unreleased

- Expanded the README and added the [documentation suite](docs/INDEX.md). Clarified the internal dashboard destination and isolated testing procedure.

## 2026-12-28

| Commit | Change |
|---|---|
| `7ad6eae` | Disabled the Gunicorn control socket in the image command to address permissions. |
| `3b34786` | Added container build, Compose database, exclusions and Docker smoke workflow. |
| `04bb6c6` | Updated the flow assertion for the greeting. |
| `12611a7` | Changed the personalized welcome template. |
| `23b7a6d` | Added Gunicorn to requirements for Render deployment. |

## 2026-12-27

| Commit | Change |
|---|---|
| `73acaab` | Introduced the Flask CI workflow. |
| `42d34f2` | Integrated authenticated Superstore reporting, dataset, templates and tests. |
| `3289621` | Established the Flask portal, local PostgreSQL helper, styles and initial flow test. |

Use [Git inspection commands](docs/GITHUB_VERSION_CONTROL.md) to examine a specific change.
