# env

`env_get`/`has_env` builtin ပေါ်က typed environment config။
Official package, version 0.1.0, MIT. Permission: `env`။

```zepa
import "env"

let port = env_int("PORT", 8080)
let debug = env_bool("DEBUG", false)
let token = env_require("API_TOKEN")
```

Export များ (`env_` prefix): `env_has`, `env_get_or`, `env_require`
(မရှိရင် variable နာမည်ပါ error), `env_require_all`, `env_int`,
`env_bool`, `env_list`, pure parser `env_parse_int/bool/list` နှင့်
`env_parse_dotenv(text)` (.env စာသားမှ map; file ကိုယ်တိုင် မဖတ်ပါ)။

မရှိတာရော အလွတ်ရော unset လို့ သတ်မှတ်သည်။ Secret ကို environment/
secret store ကယူပါ — commit မလုပ်ပါနှင့်၊ value ကို log မထုတ်ပါနှင့်။
Manifest တွင် `env = ["ZEPA_ENV"]` က `zepa add` တွင် env capability
ပြရန် ဖြစ်သည်; ကိုယ့် project ဖတ်မည့် variable များကို project
manifest တွင် ရေးပါ။
