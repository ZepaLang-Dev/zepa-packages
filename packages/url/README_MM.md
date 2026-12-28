# url

URL parse/build နှင့် query string များ။ Official package,
version 0.1.0, MIT, permission မလိုပါ: စာသားဝင်၊ အပိုင်းထွက် —
network မသုံးပါ။ Percent coding က core `url_encode` /
`url_decode` builtin များတွင်ပဲ ရှိသည်။

```zepa
import "url"

let parts = url_parse("https://example.com/docs?q=zepa+lang&page=2")
say parts["host"]
say parts["params"]["q"]
say url_with_params("https://example.com/list?page=1", {"page": 2})
```

Export များ (`url_` prefix): `url_parse` (scheme/host/port/
path/query/fragment/params map; scheme မရှိ၊ host အလွတ်၊
port မှား၊ space ပါလျှင် raise လုပ်သည်; userinfo နှင့် IPv6
literal host ကို v1 တွင် မထောက်ပံ့သေးပါ), `url_build`,
`url_query_parse`, `url_query_string`, `url_with_params`,
`url_is_http`, `url_origin`။
