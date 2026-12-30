# Testing and verification

[test_flow.py](../test_flow.py) runs one integration scenario with Flask's test client and real PostgreSQL. Importing the application may create the account table. The scenario inserts a UUID-based sample account and attempts deletion in a finally block. Cleanup does not make a shared database safe.

## Safe execution

1. Create a disposable PostgreSQL instance or service with an empty database and dedicated role. Use an isolated checkout without local environment files. Never target development, staging or production accounts.
2. In a fresh shell have the test harness inject **only test** `DATABASE_URL` and `SECRET_KEY`. Verify the target independently through the provisioning system. A variable presence check alone cannot prove isolation.
3. Install dependencies and run the following in PowerShell.

```powershell
$env:PYTHON_DOTENV_DISABLED = '1'
if (!$env:DATABASE_URL -or !$env:SECRET_KEY) { throw 'Test settings missing' }
python -m compileall -q app.py analytics_summit.py test_flow.py
python test_flow.py
```

4. Expect `Passed` and exit code zero with Python assertions enabled. On failure inspect the first assertion or startup exception privately. Retire the disposable database and close the test shell.

## Coverage

The same command checks environment defaults, normalization, invalid values and all four labels on login and registration. It also checks the active badge on welcome and dashboard. See [environment settings](ENVIRONMENT_VARIABLES.md).

The scenario checks anonymous redirects, registration page, weak input, successful registration, duplicate rejection, failed and successful sign-in, personalized greeting, internal link, dashboard title, full order count, invalid region, missing logout token, successful logout and subsequent denial.

## Additional manual checks

| Action | Expected result |
|---|---|
| Select 2017 South Furniture | 89 orders and negative profit |
| Switch tabs and hover over product | Filters remain and full label appears |
| Reset and narrow the window | Full sample returns and charts reflow |
| Sign out and request report JSON | 401 |
| Inspect page response | Cache-Control contains no-store |

These browser checks are separate from the automated scenario. See [status](PROJECT_STATUS.md) for observed results and [CI](CICD.md) for runner differences.

[Documentation index](INDEX.md)
