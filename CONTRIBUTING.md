# Contributing to Summit

Start with an observable outcome, for example keeping the region selection when switching tabs. Describe the current result, expected result and affected users. Report sensitive issues through [security guidance](SECURITY.md).

## Change process

1. Check the working tree and create a focused branch as described in [version control](docs/GITHUB_VERSION_CONTROL.md).
2. Follow the [development guide](docs/DEVELOPMENT_GUIDE.md). Keep formatting changes separate. Document any changes to filters, sample totals or database privileges.
3. Run [isolated checks](docs/TESTING.md). Include a regression case for a bug fix. Use synthetic accounts in screenshots.
4. Review `git diff --check` and `git diff --stat`. Stage intended paths individually. Keep settings, data directories and generated files outside the change.

## Suggested pull request checklist

- [ ] Explain user impact and link the relevant requirement.
- [ ] Record actual results, environment and skipped checks.
- [ ] Describe schema compatibility, rollback and documentation updates.
- [ ] Review both Actions runs for the proposed revision before merging.
