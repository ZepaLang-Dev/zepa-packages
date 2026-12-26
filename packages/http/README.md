# http

HTTP client helpers over the `http_request` builtin. Official
package, version 0.1.0, MIT. Permission: `network`. Core limits
apply (timeouts, response size, http/https only, redirects not
followed). Custom headers are not supported by the core builtin
in v1, so this package does not offer them.

```zepa
import "http"

let response = http_client_get("https://example.com")
say response["status"]
let data = http_client_get_json("https://example.com/api")
let url = http_with_query("https://example.com/search", {"q": "zepa lang"})
```

Exports: `http_client_request` (method checked), `http_client_get`,
`http_client_post`, `http_client_post_json`, `http_client_get_json`
(raises with status only on failure), `http_is_success`,
`http_query_string` (sorted, percent-encoded), `http_with_query`.
Response map: `{"status", "success", "body"}` where success means
200 <= status < 400.
