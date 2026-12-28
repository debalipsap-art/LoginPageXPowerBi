# Developer guide

After [local setup](LOCAL_SETUP.md), pick a small observable behavior and trace its inputs before editing. Importing the Flask entry point performs database work.

## Example change plan for a proposed fourth filter

1. Verify the new column in the CSV and decide whether an empty selection means all rows. Review missing values and privacy.
2. Extend the ordered query arguments in `app.py` and the matching `metrics` signature and validation in `analytics_summit.py`. Preserve existing defaults.
3. Update controls, destructuring, query parameters, reset and saved views in `templates/superstore.html`. Check cache capacity and the optional preview branch.
4. Add isolated valid, invalid and combined filter cases. Verify unfiltered totals remain unchanged. Update the [API](API_DOCUMENTATION.md) and [analysis notes](DATA_ANALYSIS.md).

## Feedback loop

Run `python -m compileall -q app.py analytics_summit.py test_flow.py` for syntax. Restart the development process after changes to loaded data. Use browser network tools to compare the requested filters to displayed values. Never copy session headers into a ticket.

For a wording change, inspect `test_flow.py` for literal assertions. For a new runtime file, adjust both `.dockerignore` and `Dockerfile`. See [workflow](DEVELOPMENT_WORKFLOW.md).

[Documentation index](INDEX.md)
