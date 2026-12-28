# Render deployment plan

This is a proposed Docker-based configuration derived from the repository. No Render service definition, live URL, build result or platform configuration is established here. Confirm available settings with the service owner.

```mermaid
flowchart LR
    G[Approved Git revision] --> B[Build root Dockerfile]
    B --> W[Render web service]
    S[Private service settings] --> W
    H[HTTPS browser] --> W
    W -->|Account SQL| P[(PostgreSQL)]
    W --> F[Image-local sample CSV]
```

## Configure an authorized staging service

1. Obtain repository and Render project access. Record the intended revision, previous release and rollback owner. Confirm whether branch changes can trigger automatic releases.
2. Provision or select a separate PostgreSQL database reachable by the web service. Confirm network, encryption and schema permissions with its owner.
3. Configure a Docker web service using the repository root and `Dockerfile`. Keep the image command. It binds `0.0.0.0` using `PORT` and imports `app:app`. The Compose hostname and host port mapping are local only.
4. Inject `DATABASE_URL` and a stable random `SECRET_KEY` through private service settings. Never copy Compose settings as a substitute. See [variable mapping](ENVIRONMENT_VARIABLES.md).
5. After approval, build the selected revision. Inspect dependency installation, Gunicorn startup and worker logs privately. Use `/` as a basic HTTP probe if needed. It does not continuously verify database health.
6. Open the assigned HTTPS origin. Confirm sign-in renders and anonymous `/dashboard` redirects. Use the [demo checks](DEMO_GUIDE.md) with authorized staging data.

If startup fails, distinguish missing variables, database reachability, permissions and Gunicorn option errors. For a regression use the [rollback procedure](DEPLOYMENT.md). Record results separately for each environment.

[Documentation index](INDEX.md)
