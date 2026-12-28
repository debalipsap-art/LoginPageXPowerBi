# Docker image and runtime

The [Dockerfile](../Dockerfile) packages the web application for Linux. It contains the sample CSV. Anyone with access to the image can extract that file.

```mermaid
flowchart TB
    subgraph Image
      P[Python 3.13 slim] --> I[Install requirements]
      I --> F[Copy Flask modules, templates, static assets and CSV]
      F --> U[Run as UID and GID 10001]
    end
    U --> G[Gunicorn on PORT]
    G --> A[app:app]
    A --> DB[(External PostgreSQL)]
```

## Build and inspect

```powershell
docker build -t summit:ci .
docker run --rm summit:ci gunicorn --version
docker run --rm summit:ci id
```

Expect the build to install dependencies and check Gunicorn's version. The inspection commands override the server command. Check for UID 10001. A build alone cannot establish database connectivity. For a full local run follow [Compose](DOCKER_COMPOSE.md).

## Runtime contract

The shell expands `PORT` (default 10000) and executes Gunicorn on all container interfaces with one worker, two threads, 120-second timeout and access logs to stdout. `--no-control-socket` addresses socket permissions for the numeric user. If the flag fails, inspect the installed Gunicorn version and help before changing privileges.

The working directory is `/app`. Bytecode writes are disabled and Python output is unbuffered. [.dockerignore](../.dockerignore) starts by excluding everything, then allows runtime inputs. The test script and local helper are absent. Rebuild after source or CSV changes. Review the allowlist before adding assets.

[Documentation index](INDEX.md)
