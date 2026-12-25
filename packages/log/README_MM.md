# log

Level ပါတဲ့ structured logging, text နှင့် JSON line။ Official
package, version 0.1.0, MIT, permission မလိုပါ: level ကို
တိုက်ရိုက်ပေးရပြီး timestamp ကို အတုမလုပ်ပါ။

```zepa
import "log"

let logger = log_new("info", "json")
let child = log_child(logger, {"request_id": "r-1"})
log_info(child, "started", {"port": 8080})
```

Export များ (`log_` prefix): `log_new`, `log_child`,
`log_format`, `log_emit`, `log_trace`, `log_debug`, `log_info`,
`log_warn`, `log_error`, `log_record_for`, `log_level_rank`။
Logger သည် map သက်သက်ဖြစ်ပြီး child က parent ကို မပြောင်းပါ။

အခြေအနေ: registry install extraction ကို CLI မှာ လုပ်နေဆဲပါ။
လောလောဆယ် vendor သို့မဟုတ် path dependency သုံးပါ။
Test: `zepa test`။
