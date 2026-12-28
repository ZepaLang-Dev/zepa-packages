# mysql

MySQL dialect SQL builder: DSN parse/build, `$1` → `?` placeholder
conversion, identifier quoting, DDL type mapping, insert/upsert,
limit/offset and transaction statements.
Official package, version 0.1.0, MIT, no permissions.

**Builder only — no driver yet.** Zepa has no MySQL network driver
builtin (that needs a tcp builtin in the runtime), so this package
cannot connect, send queries, or read rows. It builds the DSN text
and SQL text a future driver, or another client, will run.
For a database that works today, see the `sqlite` package.

```zepa
import "mysql"

let dsn = mysql_dsn_parse("app:secret@tcp(db:3306)/shop?parseTime=true")
say mysql_dsn_redact("mysql://app:secret@db:3306/shop")
# mysql://app:****@db:3306/shop

let sql = mysql_upsert("users", ["id", "name"], ["name"], "")
# INSERT INTO `users` (`id`, `name`) VALUES (?, ?)
#   ON DUPLICATE KEY UPDATE `name` = VALUES(`name`)

let page = mysql_convert_placeholders("SELECT * FROM users WHERE id = $1")
# SELECT * FROM users WHERE id = ?
```

## Exports

- Info: `mysql_info` (dialect, default port 3306, `driver: "none"`)
- DSN: `mysql_dsn_parse` (URL `mysql://`/`mariadb://` and Go-driver
  `user:pass@tcp(host:3306)/db` forms), `mysql_dsn_build` (always
  URL form, port explicit, params sorted), `mysql_dsn_redact`
  (password masked for logs)
- Placeholders: `mysql_placeholder`, `mysql_placeholders`,
  `mysql_convert_placeholders` (PostgreSQL-style `$1, $2, ...` → `?`
  when porting SQL; strings, quoted identifiers and comments are
  left alone)
- Quoting: `mysql_quote_ident` (`` `db`.`table` ``, embedded
  backticks doubled), `mysql_quote_idents`
- DDL: `mysql_type` (generic → MySQL, e.g. `bigserial` →
  `BIGINT UNSIGNED AUTO_INCREMENT`, `uuid` → `CHAR(36)`,
  `varchar(120)` carries over), `mysql_column_def`,
  `mysql_create_table` (engine/charset options, InnoDB + utf8mb4
  by default)
- Writes: `mysql_insert`, `mysql_upsert`
  (`ON DUPLICATE KEY UPDATE`; style `""`/`"values"` uses `VALUES()`,
  style `"alias"` emits the MySQL 8.0.19+ row-alias form)
- Paging: `mysql_limit_offset` (validated integer literals, limit
  `-1` = no limit), `mysql_limit_offset_params`
- Transactions: `mysql_set_isolation` (before begin; applies to the
  next transaction), `mysql_begin`, `mysql_commit`,
  `mysql_rollback`, `mysql_savepoint`, `mysql_release_savepoint`,
  `mysql_rollback_to_savepoint`, `mysql_ping_sql`

## Rules and limits

- Always bind data as parameters; never interpolate values into
  SQL. The only raw text accepted is a column `default`, which is
  caller-trusted code, never user data.
- `unix(...)` socket DSNs raise in v1; use `tcp(...)` or the URL
  form. MySQL has no `RETURNING`, so none is emitted.
- Lossy type mappings are deliberate: `jsonb` → `JSON`,
  `timestamptz` → `TIMESTAMP` (no zone stored), `uuid` → `CHAR(36)`.
- `VALUES()` in upserts is deprecated since MySQL 8.0.20 but works
  everywhere including MariaDB; `"alias"` is the modern form.
- Identifier parts over 64 characters or ending in a space raise.
  Unknown types, engines, isolation levels, duplicate columns and
  upsert update columns outside the column list raise.
