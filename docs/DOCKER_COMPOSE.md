# Docker Compose runbook

[compose.yaml](../compose.yaml) runs a local website and PostgreSQL 16. Docker Desktop must be running with Linux container support. Use an independent local database for demonstrations.

```mermaid
flowchart LR
    B[Host browser] -->|127.0.0.1 port 8080| W
    subgraph Compose default network
        W[website port 10000] -->|database port 5432| D[database]
    end
    D --> V[(postgres_data)]
```

## Start and verify

1. Supply both required Docker settings through a private `.env.docker` as described in [configuration](ENVIRONMENT_VARIABLES.md). Use a consistent Compose project directory.
2. Validate without displaying expanded secrets, build and start.

```powershell
docker compose --env-file .env.docker config --quiet
docker compose --env-file .env.docker up -d --build
docker compose --env-file .env.docker ps
```

3. Expect the database to become healthy and the website to run. The readiness probe uses `pg_isready` for `summitdb` every five seconds with a five-second timeout and ten retries. It checks database readiness, not successful application authentication.
4. Visit http://127.0.0.1:8080/ and follow the [demo](DEMO_GUIDE.md). No host database port is published. The website image is `summit-dashboard:latest`.

## Stop and recover

Run `docker compose --env-file .env.docker down` to remove services while retaining the named database volume. Do not add a volume removal flag for routine shutdown. The volume maps to `/var/lib/postgresql/data`. Changing initialization settings alone does not update existing role credentials. Coordinate any rotation with the database owner. Review logs privately if the website exits.

[Image](DOCKER.md) · [Troubleshooting](TROUBLESHOOTING.md)

[Documentation index](INDEX.md)
