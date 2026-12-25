# log

Leveled structured logging, text and JSON lines. Official
package, version 0.1.0, MIT, no permissions: the level is passed
explicitly and no timestamp is invented.

```zepa
import "log"

let logger = log_new("info", "json")
let child = log_child(logger, {"request_id": "r-1"})
log_info(child, "started", {"port": 8080})
```

Exports (flat names, `log_` prefix): `log_new`, `log_child`,
`log_format` (pure, returns the line or "" when filtered),
`log_emit`, `log_trace`, `log_debug`, `log_info`, `log_warn`,
`log_error`, `log_record_for`, `log_level_rank`. A logger is a
plain map; child loggers never mutate the parent.

Status: registry install extraction is still landing in the CLI
(see the repository README). Until then, vendor this folder or use
a path dependency. Run its own tests from this folder: `zepa test`.
