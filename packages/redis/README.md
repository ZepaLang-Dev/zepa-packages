# redis

Redis RESP2 protocol encode/decode and command builders for Zepa.
Official package, version 0.1.0, MIT, no permissions.

[မြန်မာဘာသာ](README_MM.md)

## Honest status: no TCP yet

Zepa has no TCP socket builtin yet, so **this package cannot connect
to a Redis server**. What it does today, in pure text:

- encodes commands and reply values to exact RESP2 wire text,
- decodes reply text back to values, including streaming
  "incomplete" detection for partial reads,
- builds commands (get/set/del/expire, hash, list, set, sorted set,
  pub/sub, transactions, scripts),
- returns cache-aside and lock *plans*: the commands and decisions a
  driver will execute once a TCP builtin lands.

`redis_connect_plan(config)` says this in data too:
`{"available": false, ...}` with the AUTH/SELECT handshake commands
ready. When the runtime gains TCP, the driver sends these builders'
output and feeds received text to `redis_decode`; the API above it
does not change.

Bulk payloads are Zepa text. Arbitrary binary data is not
representable yet. Bulk lengths are UTF-8 byte counts (RESP counts
bytes), so Myanmar and other non-ASCII text encodes correctly even
though Zepa `len()` counts codepoints.

```zepa
import "redis"
```

## Encode and decode

```zepa
let wire = redis_get("user:1")
# "*2\r\n$3\r\nGET\r\n$6\r\nuser:1\r\n"

let reply = redis_decode("$5\r\nhello\r\n")
# {"status": "ok", "value": "hello", "rest": ""}

redis_decode("$5\r\nhel")["status"]   # "incomplete" - read more
redis_decode_all("+OK\r\n:7\r\n")     # ["OK", 7] - a pipeline
```

Decoded values: simple string → text, integer → number, bulk →
text or `none`, array → list or `none`, error → `{"error": text}`
(check with `redis_is_error`). Malformed input raises; it never
guesses. `redis_encode_value` is the inverse for replies
(`none` → null bulk, number → integer, text → bulk, list → array;
maps have no RESP2 form and raise).

## Command builders

Every builder returns RESP text ready to send:

| Area | Builders |
| --- | --- |
| Connection | `redis_ping`, `redis_auth`, `redis_auth_user`, `redis_select` |
| Strings/keys | `redis_get`, `redis_set`, `redis_set_ex`, `redis_set_nx`, `redis_set_ex_nx`, `redis_del`, `redis_exists`, `redis_expire`, `redis_pexpire`, `redis_ttl`, `redis_pttl`, `redis_persist`, `redis_type`, `redis_scan`, `redis_incr`, `redis_incrby`, `redis_decrby` |
| Hash | `redis_hset`, `redis_hset_many` (sorted fields), `redis_hget`, `redis_hgetall`, `redis_hdel`, `redis_hexists`, `redis_hlen`, `redis_hash_from_reply` |
| List | `redis_lpush`, `redis_rpush`, `redis_lpop`, `redis_rpop`, `redis_lrange`, `redis_llen` |
| Set / sorted set | `redis_sadd`, `redis_srem`, `redis_smembers`, `redis_sismember`, `redis_zadd`, `redis_zrange` |
| Pub/sub | `redis_publish`, `redis_subscribe`, `redis_psubscribe`, `redis_unsubscribe`, `redis_punsubscribe`, `redis_pubsub_message` |
| Other | `redis_pipeline`, `redis_multi`, `redis_exec`, `redis_discard`, `redis_eval`, `redis_flushdb` |

Arguments may be text, number, or bool (`true`/`false`). Empty keys,
channels, and non-positive TTLs raise. Prefer `redis_scan` over
KEYS on a live server; KEYS blocks.

`redis_pubsub_message` folds a decoded pub/sub array into a named
map: `{"kind": "message", "channel": ..., "payload": ...}`,
`pmessage` adds `pattern`, subscribe/unsubscribe acks carry `count`.

## Config

```zepa
let config = redis_url_parse("rediss://user:pass@host:6380/2")
# {"host": "host", "port": 6380, "db": 2, "username": "user",
#  "password": "pass", "tls": true}
let plan = redis_connect_plan(config)  # available: false (no TCP yet)
```

`redis_config(host, port, db)` builds the same map directly.
Percent-escapes in URL credentials are decoded.

## Cache-aside plan

```zepa
let plan = redis_cache_aside_plan("user:1", 300)
# send plan["get"], decode the reply, then:
let decision = redis_cache_decide(reply)
# hit:  {"hit": true, "value": ...}        -> return value
# miss: {"hit": false, "value": none}      -> load from source,
#        send redis_cache_fill("user:1", value, 300), return value
# on source writes: send redis_cache_invalidate("user:1")
```

TTL `0` means no expiry. Many simultaneous misses all load the
source (stampede); `redis_lock_plan(key, token, ttl)` returns a
SET NX EX acquire command plus the compare-and-delete release
script for guarding the fill. The token must be unique per holder
and is caller-supplied — this package has no CSPRNG.

## Tests

```sh
zepa test .
```
