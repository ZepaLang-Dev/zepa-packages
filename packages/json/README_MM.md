# json

Core encode/decode builtin ထက် ပိုတဲ့ JSON helper များ။ Official
package, version 0.1.0, MIT, permission မလိုပါ။

```zepa
import "json"

let doc = json_decode("{\"user\":{\"name\":\"Smith\"}}")
say json_path(doc, "user.name", "guest")
say json_pretty(doc, 2)
```

Export များ (`json_` prefix): `json_encode`, `json_decode`,
`json_decode_or`, `json_is_valid`, `json_path` (map key နှင့်
list index, မတွေ့ရင် fallback), `json_has_path`, `json_merge`,
`json_pretty` (key sorted)။

အခြေအနေ: registry install extraction ကို CLI မှာ လုပ်နေဆဲပါ။
လောလောဆယ် vendor သို့မဟုတ် path dependency သုံးပါ။
Test: `zepa test`။
