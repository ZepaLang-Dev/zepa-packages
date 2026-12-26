# env

Typed environment config over the `env_get`/`has_env` builtins.
Official package, version 0.1.0, MIT. Permission: `env`.

```zepa
import "env"

let port = env_int("PORT", 8080)
let debug = env_bool("DEBUG", false)
let token = env_require("API_TOKEN")
```

Exports (`env_` prefix): `env_has`, `env_get_or`, `env_require`
(raises naming the variable), `env_require_all`, `env_int`,
`env_bool` (`true/1/yes/on`, `false/0/no/off`), `env_list`,
pure parsers `env_parse_int/bool/list`, and `env_parse_dotenv(text)`
(.env text to map; this package reads no file itself, so it needs
no filesystem permission).

Missing and empty both count as unset. Secrets come from the
environment or a secret store — never commit them, never log values.
The manifest declares `env = ["ZEPA_ENV"]` to surface the env
capability at `zepa add` time; list the variables your own project
reads in your project manifest.
