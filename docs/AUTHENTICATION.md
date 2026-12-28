# Authentication and session flow

[app.py](../app.py) uses Flask's signed cookie named `summit_session` with SameSite Lax. A signed session can be read by its holder. Keep confidential information out of it.

```mermaid
flowchart TD
    A[Protected request] --> B{Session uid present?}
    B -->|Yes| C{Account exists?}
    B -->|No| D{Report request?}
    C -->|No| E[Clear session]
    E --> D
    D -->|Yes| F[401]
    D -->|No| G[Redirect to sign-in]
    C -->|Yes| H[Render page or compute report]
```

## Registration and login

```mermaid
sequenceDiagram
    actor Visitor
    participant Flask
    participant DB as PostgreSQL
    Visitor->>Flask: GET /register
    Flask-->>Visitor: Form and session
    Visitor->>Flask: POST /register with form token
    Flask->>DB: Insert normalized account and hash
    DB-->>Flask: New ID
    Flask-->>Visitor: Redirect to sign-in with confirmation
    Visitor->>Flask: GET / then POST / with form token
    Flask->>DB: Look up ID and hash by email
    DB-->>Flask: Account match
    Flask->>Flask: Verify hash, clear session, set uid
    Flask-->>Visitor: Redirect to /welcome
    Visitor->>Flask: GET /welcome
    Flask->>DB: Resolve username
    Flask-->>Visitor: Greeting and logout form
```

The diagram follows successful requests. `csrf()` rejects POST requests without a matching existing token and initializes one when needed. After successful login the next GET supplies a new one. Reload stale forms after signing in elsewhere in the same browser.

- Email must match the basic address pattern and fit 254 characters. Trimmed username length is 1–60.
- Registration requires 8–128 characters, a letter, a digit and matching confirmation. Werkzeug generates and verifies hashes.
- Duplicate registration gets specific feedback. Invalid login uses a shared failure message. Logout clears session state after token validation.

No account recovery or administrator role is implemented. See [security review](SECURITY_GUIDE.md).

[Documentation index](INDEX.md)
