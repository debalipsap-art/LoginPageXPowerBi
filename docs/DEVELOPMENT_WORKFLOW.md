# Development workflow

Use this sequence for a small, reviewable change. The example follows a proposed correction to dashboard link wording.

| Phase | Action | Evidence to retain |
|---|---|---|
| Scope | Confirm the desired label and preserve the internal destination | Approved text and route |
| Inspect | Read `templates/welcome.html`, `app.py` and `test_flow.py` | Existing link and literal greeting assertions |
| Edit | Update related wording, tests and user instructions together | Focused diff |
| Verify | Run the isolated flow and click through in a browser | Test exit status and observed navigation |
| Package | Rebuild the image if runtime files changed | Image identifier and smoke result |
| Review | Compare the requested outcome to the diff and both CI jobs | Revision and review notes |
| Release | Obtain authorization and follow the environment runbook | Previous version and rollback decision |

## Failure handling

A failing test may identify an accidental contract change. Decide whether the behavior or expectation is wrong before editing either. If the native app succeeds and the container fails, check the build context and startup command. If the change affects data, rehearse recovery before release.

[Contributing](../CONTRIBUTING.md) · [Developer guide](DEVELOPMENT_GUIDE.md) · [Deployment](DEPLOYMENT.md)

[Documentation index](INDEX.md)
