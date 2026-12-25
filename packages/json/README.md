# json

JSON helpers beyond the core encode/decode builtins. Official
package, version 0.1.0, MIT, no permissions.

```zepa
import "json"

let doc = json_decode("{\"user\":{\"name\":\"Smith\"}}")
say json_path(doc, "user.name", "guest")
say json_pretty(doc, 2)
```

Exports (flat names, `json_` prefix): `json_encode`,
`json_decode`, `json_decode_or`, `json_is_valid`, `json_path`
(dotted map keys and list indexes, fallback on a miss),
`json_has_path`, `json_merge` (shallow, overrides win),
`json_pretty` (sorted keys).

Status: registry install extraction is still landing in the CLI
(see the repository README). Until then, vendor this folder or use
a path dependency. Run its own tests from this folder: `zepa test`.
