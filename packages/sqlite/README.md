# sqlite

SQLite helpers over the guest `db_*` builtins. Requires Zepa with guest
SQLite (master / next release after v2.12.0). Permission: filesystem write.

```zepa
import "sqlite"
let db = sqlite_memory()
sqlite_exec(db, "CREATE TABLE tasks (id INTEGER PRIMARY KEY, title TEXT, done INTEGER)", [])
sqlite_exec(db, "INSERT INTO tasks (title, done) VALUES (?, ?)", ["learn", false])
let rows = sqlite_query(db, "SELECT id, title FROM tasks WHERE done = ?", [false])
sqlite_close(db)
```

Always bind data with `?` params — never interpolate values into SQL.
Exports: `sqlite_open/memory/exec/query/query_one/count/begin/commit/rollback/close`.
REAL/BLOB cells and `RETURNING` are not supported in v1 (cast in SQL).
