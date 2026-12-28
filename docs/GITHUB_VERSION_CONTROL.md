# Git and GitHub review

Use local history to establish the code under review. The baseline examined here ends at `7ad6eae`. See [change history](../CHANGELOG.md) for the eight commits.

```powershell
git status --short
git branch --show-current
git log -8 --format="%h %as %s"
git show --stat 7ad6eae
git diff --stat
git diff --check
```

An empty status means no visible pending changes under the current ignore rules. A clean diff check does not validate behavior or untracked files.

## Suggested collaboration process

1. Start from an agreed base. Protect existing work before switching. For example, use `git switch -c docs/report-contract` in a clean checkout.
2. Keep changes focused. Review `.gitignore` coverage for private settings, local storage, virtual environments and bytecode. Ignore rules do not remove previously tracked content.
3. Stage specific reviewed files and inspect `git diff --cached --stat`. Verify staged content privately before committing.
4. When authorized, open a pull request against `main`. Include test evidence, a data-impact note and rollback instructions. Match [Actions](CICD.md) results to the latest revision.

Branch protection, remote permissions and automatic deployment settings cannot be inferred from workflow triggers. See [contribution guidance](../CONTRIBUTING.md).

[Documentation index](INDEX.md)
