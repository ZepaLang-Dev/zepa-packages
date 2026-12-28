# url

URL parse/build and query strings. Official package, version
0.1.0, MIT, no permissions: text in, parts out — no network
access. Percent coding stays with the core `url_encode` /
`url_decode` builtins; this package never shadows them.

```zepa
import "url"

let parts = url_parse("https://example.com/docs?q=zepa+lang&page=2")
say parts["host"]
say parts["params"]["q"]
say url_with_params("https://example.com/list?page=1", {"page": 2})
```

Exports (`url_` prefix): `url_parse` (scheme/host/port/path/
query/fragment/params map; raises on missing scheme, empty host,
bad port, spaces, userinfo, or IPv6 literal hosts — the last two
are not supported in v1), `url_build`, `url_query_parse`
(`+` is space, `%2B` is a literal plus, repeated keys: last
wins), `url_query_string` (sorted keys, percent-encoded),
`url_with_params`, `url_is_http`, `url_origin`.
