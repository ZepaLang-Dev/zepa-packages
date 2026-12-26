# http

`http_request` builtin ပေါ်က HTTP client helper များ။ Official
package, version 0.1.0, MIT. Permission: `network`။ Core limit
များ သက်ရောက်သည် (timeout, response size, http/https သာ,
redirect မလိုက်)။ Custom header ကို core builtin v1 တွင်
မရသေးသဖြင့် ဒီ package ကလည်း မပေးပါ။

```zepa
import "http"

let response = http_client_get("https://example.com")
say response["status"]
let data = http_client_get_json("https://example.com/api")
```

Export များ: `http_client_request`, `http_client_get`,
`http_client_post`, `http_client_post_json`, `http_client_get_json`,
`http_is_success`, `http_query_string`, `http_with_query`။
Response map: `{"status", "success", "body"}`။
