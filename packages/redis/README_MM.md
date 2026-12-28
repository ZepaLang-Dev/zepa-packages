# redis

Zepa အတွက် Redis RESP2 protocol encode/decode နှင့် command
builder များ။ Official package 0.1.0, MIT, permission မလိုပါ။

[English](README.md)

## အမှန်အတိုင်း အခြေအနေ: TCP မရှိသေးပါ

Zepa တွင် TCP socket builtin မရှိသေးသောကြောင့် **ဤ package သည်
Redis server သို့ မချိတ်ဆက်နိုင်သေးပါ**။ ယခု pure text ဖြင့်
လုပ်နိုင်သည်များမှာ:

- command နှင့် reply value များကို RESP2 wire text အတိအကျ
  encode လုပ်ခြင်း၊
- reply text ကို value ပြန် decode လုပ်ခြင်း (partial read အတွက်
  "incomplete" စစ်ဆေးမှုပါဝင်)၊
- command များ ဆောက်ခြင်း (get/set/del/expire, hash, list, set,
  sorted set, pub/sub, transaction, script)၊
- cache-aside နှင့် lock *plan* များ ပြန်ပေးခြင်း — TCP builtin
  ရလာသောအခါ driver က လုပ်ဆောင်မည့် command နှင့် ဆုံးဖြတ်ချက်များ။

`redis_connect_plan(config)` ကလည်း ဤအချက်ကို data အနေဖြင့်
ပြောထားသည်: `{"available": false, ...}` နှင့် AUTH/SELECT
handshake command များ အသင့်ပါဝင်သည်။ Runtime တွင် TCP ရလာလျှင်
driver က builder များ၏ output ကို ပို့ပြီး ရလာသော text ကို
`redis_decode` သို့ ပေးမည်; အပေါ်ပိုင်း API ပြောင်းစရာ မလိုပါ။

Bulk payload များသည် Zepa text ဖြစ်သည်။ Arbitrary binary data
ကို ကိုယ်စားမပြုနိုင်သေးပါ။ Bulk length သည် UTF-8 byte အရေအတွက်
ဖြစ်သည် (RESP က byte ရေတွက်သည်)၊ ထို့ကြောင့် Zepa `len()` က
codepoint ရေတွက်သော်လည်း မြန်မာစာနှင့် အခြား non-ASCII text
များ မှန်ကန်စွာ encode ဖြစ်သည်။

```zepa
import "redis"
```

## Encode နှင့် decode

```zepa
let wire = redis_get("user:1")
# "*2\r\n$3\r\nGET\r\n$6\r\nuser:1\r\n"

let reply = redis_decode("$5\r\nhello\r\n")
# {"status": "ok", "value": "hello", "rest": ""}

redis_decode("$5\r\nhel")["status"]   # "incomplete" - ဆက်ဖတ်ရန်
redis_decode_all("+OK\r\n:7\r\n")     # ["OK", 7] - pipeline
```

Decode value များ: simple string → text, integer → number,
bulk → text သို့မဟုတ် `none`, array → list သို့မဟုတ် `none`,
error → `{"error": text}` (`redis_is_error` ဖြင့် စစ်ပါ)။
ပုံစံမမှန်သော input သည် raise လုပ်သည်; ခန့်မှန်းမပေးပါ။
`redis_encode_value` သည် reply အတွက် ပြောင်းပြန်ဖြစ်သည်
(`none` → null bulk, number → integer, text → bulk, list → array;
map တွင် RESP2 ပုံစံ မရှိသောကြောင့် raise လုပ်သည်)။

## Command builder များ

Builder တိုင်းသည် ပို့ရန် အသင့်ဖြစ်သော RESP text ပြန်ပေးသည်:

| အပိုင်း | Builder များ |
| --- | --- |
| Connection | `redis_ping`, `redis_auth`, `redis_auth_user`, `redis_select` |
| String/key | `redis_get`, `redis_set`, `redis_set_ex`, `redis_set_nx`, `redis_set_ex_nx`, `redis_del`, `redis_exists`, `redis_expire`, `redis_pexpire`, `redis_ttl`, `redis_pttl`, `redis_persist`, `redis_type`, `redis_scan`, `redis_incr`, `redis_incrby`, `redis_decrby` |
| Hash | `redis_hset`, `redis_hset_many` (field အစီအစဉ် sorted), `redis_hget`, `redis_hgetall`, `redis_hdel`, `redis_hexists`, `redis_hlen`, `redis_hash_from_reply` |
| List | `redis_lpush`, `redis_rpush`, `redis_lpop`, `redis_rpop`, `redis_lrange`, `redis_llen` |
| Set / sorted set | `redis_sadd`, `redis_srem`, `redis_smembers`, `redis_sismember`, `redis_zadd`, `redis_zrange` |
| Pub/sub | `redis_publish`, `redis_subscribe`, `redis_psubscribe`, `redis_unsubscribe`, `redis_punsubscribe`, `redis_pubsub_message` |
| အခြား | `redis_pipeline`, `redis_multi`, `redis_exec`, `redis_discard`, `redis_eval`, `redis_flushdb` |

Argument များသည် text, number သို့မဟုတ် bool (`true`/`false`)
ဖြစ်နိုင်သည်။ Key/channel အလွတ်နှင့် TTL အပေါင်းမဟုတ်လျှင် raise
လုပ်သည်။ Live server တွင် KEYS အစား `redis_scan` ကို သုံးပါ;
KEYS က block လုပ်သည်။

`redis_pubsub_message` သည် decode လုပ်ပြီးသား pub/sub array ကို
အမည်ပါ map အဖြစ် ပြောင်းပေးသည်:
`{"kind": "message", "channel": ..., "payload": ...}`,
`pmessage` တွင် `pattern` ထပ်ပါသည်၊ subscribe/unsubscribe ack
တွင် `count` ပါသည်။

## Config

```zepa
let config = redis_url_parse("rediss://user:pass@host:6380/2")
# {"host": "host", "port": 6380, "db": 2, "username": "user",
#  "password": "pass", "tls": true}
let plan = redis_connect_plan(config)  # available: false (TCP မရှိသေး)
```

`redis_config(host, port, db)` ဖြင့် တူညီသော map ကို တိုက်ရိုက်
ဆောက်နိုင်သည်။ URL credential များရှိ percent-escape များကို
decode လုပ်ပေးသည်။

## Cache-aside plan

```zepa
let plan = redis_cache_aside_plan("user:1", 300)
# plan["get"] ကို ပို့ပြီး reply ကို decode လုပ်ပါ၊ ထို့နောက်:
let decision = redis_cache_decide(reply)
# hit:  {"hit": true, "value": ...}        -> value ပြန်ပေးပါ
# miss: {"hit": false, "value": none}      -> source မှ load လုပ်ပြီး
#        redis_cache_fill("user:1", value, 300) ပို့ကာ value ပြန်ပေးပါ
# source တွင် ရေးသားသောအခါ: redis_cache_invalidate("user:1") ပို့ပါ
```

TTL `0` ဆိုသည်မှာ သက်တမ်းကုန်ဆုံးချိန် မရှိဟု ဆိုလိုသည်။
Miss များစွာ တစ်ပြိုင်နက် ဖြစ်လျှင် အားလုံး source ကို load
လုပ်ကြသည် (stampede); fill ကို ကာကွယ်ရန်
`redis_lock_plan(key, token, ttl)` က SET NX EX acquire command
နှင့် compare-and-delete release script ပြန်ပေးသည်။ Token သည်
holder တစ်ဦးချင်းအတွက် unique ဖြစ်ရမည်ဖြစ်ပြီး caller က
ပေးရသည် — ဤ package တွင် CSPRNG မရှိပါ။

## Tests

```sh
zepa test .
```
