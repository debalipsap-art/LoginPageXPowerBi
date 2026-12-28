# Reconstructed example prompts

**All prompts below are reconstructed examples.** No original prompt transcript was identified in the tracked project. These illustrate repeatable tasks based on existing files and do not attribute authorship.

## Account portal

> Trace registration and login in app.py and templates/portal.html. Explain normalization, validation order, duplicate handling, session changes and CSRF rejection. Give a sequence diagram and list any behavior that is only inferred. Use no credentials.

Check the result against [authentication](AUTHENTICATION.md).

## Analytics and browser behavior

> Review analytics_summit.py and templates/superstore.html. Map each card to its JSON key. Explain distinct orders, mean discount and calendar-month grouping. Reproduce the 2017 South Furniture selection without importing the Flask entry point.

Verify against [sample figures](DATA_ANALYSIS.md).

## Container review

> Compare Dockerfile, .dockerignore and compose.yaml. Draw the network and explain startup order, the non-root user and why changing an initialization setting may leave an existing database unchanged. Do not open environment files or expand Compose secrets.

Review against [Compose](DOCKER_COMPOSE.md).

## Regression and delivery

> Inspect test_flow.py and both Actions workflows. Separate automated assertions from proposed browser checks. Explain how to run against a disposable PostgreSQL database and how to confirm the tested revision. Do not trigger a workflow, push or deploy.

Check [CI](CICD.md) and record actual test output separately. For future prompts include permitted files, prohibited actions, acceptance criteria and required evidence.

[Documentation index](INDEX.md)
