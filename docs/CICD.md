# Continuous integration and release boundary

Two independent GitHub Actions workflows run for pushes to `main`, pull requests targeting `main` and manual dispatch. Both request read-only repository contents on Ubuntu runners. Neither workflow publishes an image or invokes Render.

```mermaid
flowchart LR
    E[Push, PR or manual trigger] --> F[Summit Dashboard CI]
    E --> D[Summit Docker]
    F --> R[Review results for revision]
    D --> R
    R -.->|Proposed approval| X[Separate deployment]
```

## Job steps

```mermaid
flowchart TD
    subgraph Flask job
        A[PostgreSQL 17 service] --> B[Checkout and Python 3.13]
        B --> C[Install dependencies]
        C --> D[Compile three modules]
        D --> E[Run test_flow.py]
    end
    subgraph Docker job
        F[PostgreSQL 16 service] --> G[Checkout and build summit:ci]
        G --> H[Run with Linux host networking]
        H --> I[Retry GET login and check password field text]
        I --> J[Check dashboard returns 302]
        J --> K[Exit trap logs and removes container]
    end
```

[Flask CI](../.github/workflows/ci.yml) uses checkout v4 and setup-python v5. [Docker CI](../.github/workflows/docker-check.yml) has a ten-minute job timeout and probes port 10000. Both use a service database named `summit_test` on port 5432. Workflow-specific test settings must stay separate from real credentials.

## Review a run

Open Actions, select the workflow and match its commit to the review revision. Inspect the first failing step. Separate service readiness, dependency installation, startup and assertion failures. The final success echo is meaningful only when the job actually ran. Container checks do not test registration or chart rendering.

[Testing](TESTING.md) · [Release procedure](DEPLOYMENT.md)

[Documentation index](INDEX.md)
