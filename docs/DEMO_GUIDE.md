# Practical demonstration

Plan for a short local walkthrough followed by delivery evidence. Prepare Docker Desktop, private Compose settings, a synthetic account and authorized read access to GitHub Actions and Render. Close private tabs, hide notifications and avoid showing credentials, raw logs or environment panels.

## 1. Docker Desktop

1. Start Docker Desktop and wait for the engine. From the project root run the commands below.
2. Open the Containers view and expand the Compose project. Identify the database and website. Explain that only the website publishes a loopback port.

```powershell
docker compose --env-file .env.docker up -d --build
docker compose --env-file .env.docker ps
```

Expect a healthy database and running website. If unavailable use a prepared [native instance](LOCAL_SETUP.md) and disclose the change.

## 2. Application

1. Open http://127.0.0.1:8080/dashboard in a fresh browser. Show the sign-in redirect.
2. Register a new synthetic account privately or use a prepared one. Sign in, show the greeting and open the internal dashboard.
3. Reset to 5,009 orders. Choose 2017 South Furniture and highlight 89 orders and negative profit. Compare the 2016 shortcut.
4. Open both analysis tabs, hover over a product and demonstrate a region filter. Reset, sign out and revisit the protected page.

## 3. GitHub Actions

Run `git rev-parse --short HEAD`. In the repository Actions view select **Summit Dashboard CI** and **Summit Docker**. Match each existing run to the intended commit. Show the job summaries and explain the difference between a full flow and an HTTP smoke check. Report missing or failed runs accurately. Do not trigger a release during the demo.

## 4. Render

Open the authorized service overview. Check the deployed revision, service status and latest deployment event. If an approved live origin exists, open it in a fresh browser and verify anonymous redirects. Use a prepared staging account only with authorization. If access or deployment evidence is unavailable, present the [proposed architecture](RENDER_DEPLOYMENT.md) and mark the cloud segment unverified.

## 5. Close

Sign out everywhere. Stop local services with `docker compose --env-file .env.docker down`. Retain the volume. Record the revision, environment, checks shown and any deviations.

[Executive briefing](CEO_PRESENTATION.md)

[Documentation index](INDEX.md)
