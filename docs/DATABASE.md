# Database model and lifecycle

PostgreSQL persists login identities. The only application table declared in [app.py](../app.py) is `portal_users`. The CSV is independent. The diagram shows the complete declared model.

```mermaid
erDiagram
    portal_users {
        bigint id PK "generated always as identity"
        varchar username "60 characters"
        varchar email UK "254 characters"
        text password_hash "Werkzeug output"
    }
```

All columns are non-null. Usernames can repeat. The application trims and lowercases email before lookup and insert. The unique constraint applies to the stored value. There is no explicit case-insensitive index.

## Lifecycle and checks

1. Provide a reachable database and role with appropriate schema and table rights. The startup connection executes `CREATE TABLE IF NOT EXISTS`. Existing columns are not reconciled.
2. Inspect metadata through an authorized SQL session without selecting account records.

```sql
SELECT column_name, data_type, character_maximum_length, is_nullable
FROM information_schema.columns
WHERE table_schema = current_schema() AND table_name = 'portal_users'
ORDER BY ordinal_position;
```

3. Expect the four columns above. If absent check database selection, search path and schema permissions.
4. Registration uses `ON CONFLICT (email) DO NOTHING RETURNING id`. Login reads the ID and hash. Protected pages look up the username. Reports check existence. Psycopg connection contexts manage commit or rollback and close.

## Storage and change control

Local storage uses `.pgdata` or Compose volume `postgres_data`. External service storage is operator-managed. Before schema changes back up, restore into an isolated target, compare metadata and rehearse a migration and rollback. No migration runner or backup job is included.

[Operations](ADMIN_GUIDE.md) · [Authentication](AUTHENTICATION.md)

[Documentation index](INDEX.md)
