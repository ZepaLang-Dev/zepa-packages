# postgres

PostgreSQL dialect SQL builder: DSN parse/build, `?` → `$1`
placeholder conversion, identifier quoting, DDL type mapping,
insert/upsert, limit/offset and transaction statements.
Official package, version 0.1.0, MIT, no permissions.

**Builder only — no driver yet.** Zepa has no PostgreSQL network
driver builtin (that needs a tcp builtin in the runtime), so this
package cannot connect, send queries, or read rows. It builds the
DSN text and SQL text a future driver, or another client, will run.
For a database that works today, see the `sqlite` package.

```zepa
import "postgres"

let dsn = postgres_dsn_parse("postgres://app:secret@db:5432/shop?sslmode=require")
say postgres_dsn_redact("postgres://app:secret@db:5432/shop")
# postgres://app:****@db:5432/shop

let sql = postgres_upsert("users", ["id", "name"], ["id"], ["name"])
# INSERT INTO "users" ("id", "name") VALUES ($1, $2)
#   ON CONFLICT ("id") DO UPDATE SET "name" = EXCLUDED."name"

let page = postgres_convert_placeholders("SELECT * FROM users WHERE id = ?")
# SELECT * FROM users WHERE id = $1
```

## Exports

- Info: `postgres_info` (dialect, default port 5432, `driver: "none"`)
- DSN: `postgres_dsn_parse` (URL `postgres://`/`postgresql://` and
  keyword/value `host=... dbname=...` forms), `postgres_dsn_build`
  (always URL form, port explicit, params sorted),
  `postgres_dsn_redact` (password masked for logs)
- Placeholders: `postgres_placeholder`, `postgres_placeholders`,
  `postgres_convert_placeholders` (`?` → `$1, $2, ...`, `??` is a
  literal `?`; strings, quoted identifiers, comments and
  dollar-quoted bodies are left alone)
- Quoting: `postgres_quote_ident` (`"schema"."table"`, embedded
  quotes doubled), `postgres_quote_idents`
- DDL: `postgres_type` (generic → PostgreSQL, e.g. `json` → `JSONB`,
  `blob` → `BYTEA`, `uint` → `BIGINT`, `varchar(120)` carries over),
  `postgres_column_def`, `postgres_create_table`
- Writes: `postgres_insert` (optional `RETURNING`),
  `postgres_upsert` (`ON CONFLICT ... DO UPDATE` / `DO NOTHING`)
- Paging: `postgres_limit_offset` (validated integer literals,
  limit `-1` = no limit), `postgres_limit_offset_params`
- Transactions: `postgres_begin` (isolation level, read-only),
  `postgres_commit`, `postgres_rollback`, `postgres_savepoint`,
  `postgres_release_savepoint`, `postgres_rollback_to_savepoint`,
  `postgres_ping_sql`

## Rules and limits

- Always bind data as parameters; never interpolate values into
  SQL. The only raw text accepted is a column `default`, which is
  caller-trusted code, never user data.
- An empty host in a URL DSN means a unix socket in libpq; v1 raises
  instead of guessing. Give a host.
- Identifier parts over 63 characters raise (PostgreSQL would
  silently truncate them).
- Unknown generic types, isolation levels, duplicate columns and
  upsert update columns outside the column list raise.
