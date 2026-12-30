# zepa-packages

[Zepa programming language](https://github.com/hidecard/zepa) (.zp)
အတွက် official package registry, ZepaLang-Dev က ထိန်းသိမ်းသည်။

[English](README.md)

## ဒါ ဘာလဲ

**Static registry** ဖြစ်ပါတယ်: GitHub Pages က serve လုပ်တဲ့
file သက်သက်၊ server မလိုပါ။

- [`index.json`](index.json) — Zepa CLI ဖတ်တဲ့ package index
- [`index.json.sha256`](index.json.sha256) — index ရဲ့ checksum
- [`templates/index.json`](templates/index.json) — template index
- [`packages/`](packages/) — official package source နှင့် artifact
- [`schema/`](schema/) — index နှစ်ခုရဲ့ JSON Schema
- [`tools/`](tools/) — deterministic packer နှင့် validator

## Official packages (79 live)

Registry live: **package 79 ခု** (`web` 0.2.0, ကျန် 78 ခု 0.1.0), Zepa v2.14.0 တွင် `zepa add <name>` ဖြင့် install လုပ်နိုင်သည်။ Index signing ကျန်သေးသည် — SHA-256 checksum စစ်ဆေးမှုသာဖြစ်သည်။

| Package | Version | Permission | လုပ်ဆောင်ချက် |
| --- | --- | --- | --- |
| `csv` | 0.1.0 | မရှိ | RFC 4180 parse/write (Zepa >=2.13.0 လို) |
| `datetime` | 0.1.0 | မရှိ | UTC ISO-8601 parse/format (Zepa >=2.13.0 လို) |
| `env` | 0.1.0 | env | Typed env config, .env parse (Zepa >=2.13.0 လို) |
| `http` | 0.1.0 | network | Client get/post/JSON (Zepa >=2.13.0 လို) |
| `json` | 0.1.0 | မရှိ | Safe decode, path lookup, merge, pretty print |
| `jwt` | 0.1.0 | မရှိ | HS256 sign/verify (Zepa >=2.13.0 လို) |
| `log` | 0.1.0 | မရှိ | Level ပါ structured logging |
| `markdown` | 0.1.0 | မရှိ | Builder + escape, headings/links, safe HTML render (Zepa >=2.13.0 လို) |
| `semver` | 0.1.0 | မရှိ | Semver parse/compare/bump, requirement စစ်ဆေးခြင်း (Zepa >=2.13.0 လို) |
| `sqlite` | 0.1.0 | filesystem:write | SQLite helper (Zepa >=2.13.0 လို) |
| `test` | 0.1.0 | မရှိ | Assertion helper နှင့် case runner |
| `url` | 0.1.0 | မရှိ | URL parse/build, query string, origin (Zepa >=2.13.0 လို) |
| `validate` | 0.1.0 | မရှိ | Email/URL/မြန်မာ mobile/slug/UUID စစ်ဆေးခြင်း (Zepa >=2.13.0 လို) |
| `path` | 0.1.0 | မရှိ | Path text helpers (Zepa >=2.13.0 လို) |
| `money` | 0.1.0 | မရှိ | Minor-unit money helpers (Zepa >=2.13.0 လို) |
| `color` | 0.1.0 | မရှိ | Hex/RGB color helpers (Zepa >=2.13.0 လို) |
| `text` | 0.1.0 | မရှိ | Text helpers: pad, repeat, reverse, truncate, title, case conversion, wrap. (needs Zepa >=2.13.0) |
| `collections` | 0.1.0 | မရှိ | List/map/set helpers: sort, unique, chunk, zip, pick/omit, set operations. (needs Zepa >=2.13.0) |
| `math` | 0.1.0 | မရှိ | Integer math: clamp, gcd/lcm, pow, prime, factorial, percent permille. (needs Zepa >=2.13.0) |
| `stats` | 0.1.0 | မရှိ | Statistics over integer lists: mean, median, mode, variance, percentile. (needs Zepa >=2.13.0) |
| `encoding` | 0.1.0 | မရှိ | Encoding/hash helpers: hex, base64url, SHA-256, HMAC, deterministic UUID. (needs Zepa >=2.13.0) |
| `ini` | 0.1.0 | မရှိ | INI config text parse/encode: sections, key=value, comments. (needs Zepa >=2.13.0) |
| `template` | 0.1.0 | မရှိ | Tiny {{key}} template render + HTML escaping. No code execution. (needs Zepa >=2.13.0) |
| `glob` | 0.1.0 | မရှိ | Glob matching: * ? and character-free patterns, match_any. (needs Zepa >=2.13.0) |
| `mime` | 0.1.0 | မရှိ | MIME type by file extension + category checks. Text only. (needs Zepa >=2.13.0) |
| `toml` | 0.1.0 | မရှိ | TOML subset parse/encode: sections, strings, integers, booleans, string lists. (needs Zepa >=2.13.0) |
| `yaml` | 0.1.0 | မရှိ | YAML subset parse/encode: nested maps by indent, lists, scalars. (needs Zepa >=2.13.0) |
| `xml` | 0.1.0 | မရှိ | XML subset: escape, element builder, simple parse to maps. (needs Zepa >=2.13.0) |
| `html` | 0.1.0 | မရှိ | HTML helpers: escape, builders, strip tags. (needs Zepa >=2.13.0) |
| `diff` | 0.1.0 | မရှိ | Line diff (LCS): unified-style output and similarity permille. (needs Zepa >=2.13.0) |
| `pagination` | 0.1.0 | မရှိ | Pagination: page slice, meta, page window. (needs Zepa >=2.13.0) |
| `cache` | 0.1.0 | မရှိ | LRU cache as pure data: get/put/evict, capacity bound. (needs Zepa >=2.13.0) |
| `queue` | 0.1.0 | မရှိ | Queue and stack as pure data. (needs Zepa >=2.13.0) |
| `retry` | 0.1.0 | မရှိ | Retry backoff schedules: exponential, capped, deterministic jitter. (needs Zepa >=2.13.0) |
| `geo` | 0.1.0 | မရှိ | Geo helpers in microdegrees: distance approx, bbox, midpoint. (needs Zepa >=2.13.0) |
| `phone` | 0.1.0 | မရှိ | Myanmar phone normalize/format/operator prefix, international form. (needs Zepa >=2.13.0) |
| `i18n` | 0.1.0 | မရှိ | i18n helpers: message format, plural rules EN/MM, number grouping. (needs Zepa >=2.13.0) |
| `units` | 0.1.0 | မရှိ | Units: bytes/duration/length format+parse, temperature permille. (needs Zepa >=2.13.0) |
| `slug` | 0.1.0 | မရှိ | Slugify, slug check, unique slug. (needs Zepa >=2.13.0) |
| `password` | 0.1.0 | မရှိ | Password strength and policy checks. Generation needs CSPRNG (not included). (needs Zepa >=2.13.0) |
| `cookies` | 0.1.0 | မရှိ | Cookie header parse/build and Set-Cookie builder. (needs Zepa >=2.13.0) |
| `headers` | 0.1.0 | မရှိ | HTTP headers: case-insensitive map, parse/encode text block. (needs Zepa >=2.13.0) |
| `router` | 0.1.0 | မရှိ | Path router: /users/:id pattern match and path building. (needs Zepa >=2.13.0) |
| `cron` | 0.1.0 | မရှိ | Cron expression parse/match/next minute (5 fields). (needs Zepa >=2.13.0) |
| `cli` | 0.1.0 | မရှိ | CLI argument parsing over a list: flags, values, positionals, help. (needs Zepa >=2.13.0) |
| `terminal` | 0.1.0 | မရှိ | Terminal ANSI colors/styles, strip, visible width pad. (needs Zepa >=2.13.0) |
| `ai` | 0.1.0 | မရှိ | AI helpers: token estimate, text chunking, chat messages, embedding cosine/top-k (integer permille). (needs Zepa >=2.13.0) |
| `ml` | 0.1.0 | မရှိ | Machine-learning metrics: accuracy/precision/recall/F1 permille, confusion, split, normalize. (needs Zepa >=2.13.0) |
| `nlp` | 0.1.0 | မရှိ | NLP helpers: tokenize, word frequency, top words, stopwords, simple sentiment. (needs Zepa >=2.13.0) |
| `seo` | 0.1.0 | မရှိ | Web SEO helpers: meta/OpenGraph tags, robots.txt, sitemap.xml, slug. (needs Zepa >=2.13.0) |
| `webhook` | 0.1.0 | မရှိ | Webhook helpers: HMAC-SHA256 sign/verify payloads, event envelope. (needs Zepa >=2.13.0) |
| `android` | 0.1.0 | မရှိ | Android helpers: dp/px, version code, permission names, deep links, FCM payload. (needs Zepa >=2.13.0) |
| `iot` | 0.1.0 | မရှိ | IoT helpers: temperature x10, sensor ranges/alerts, telemetry, battery percent. (needs Zepa >=2.13.0) |
| `mqtt` | 0.1.0 | မရှိ | MQTT helpers: topic build/validate, +/# wildcard match, QoS, message envelope. (needs Zepa >=2.13.0) |
| `geojson` | 0.1.0 | မရှိ | GeoJSON helpers: scaled-integer points/features/collections, bbox, validation. (needs Zepa >=2.13.0) |
| `web` | 0.2.0 | မရှိ | Zepa Web framework core (Shape/Action/Screen): routing, ORM/migrations, admin, auth/session/CSRF, templates, forms, SPA/Inertia protocol (dispatch core v2.14 တွင်ပါ; http_serve master တွင် v2.15 အတွက်, v2.14.0 တွင်မပါ) (needs Zepa >=2.13.0) |
| `mongodb` | 0.1.0 | မရှိ | MongoDB pure builders: connection URI, filter/update documents, aggregation pipeline, index spec, BSON-ish JSON. No driver yet. (needs Zepa >=2.13.0) |
| `mysql` | 0.1.0 | မရှိ | MySQL dialect SQL builder: DSN, placeholders, quoting, DDL, upsert. No driver yet. (needs Zepa >=2.13.0) |
| `orm` | 0.1.0 | မရှိ | Pure SQL builder: models, relations, querysets, additive migrations; ? binds only. (needs Zepa >=2.13.0) |
| `postgres` | 0.1.0 | မရှိ | PostgreSQL dialect SQL builder: DSN, placeholders, quoting, DDL, upsert. No driver yet. (needs Zepa >=2.13.0) |
| `redis` | 0.1.0 | မရှိ | Redis RESP2 protocol encode/decode and command builders. No TCP builtin yet: pure text, no socket. (needs Zepa >=2.13.0) |
| `rag` | 0.1.0 | မရှိ | RAG အကူ: document chunk၊ keyword retrieval score၊ citation ပါ context ဆောက်။ (needs Zepa >=2.13.0) |
| `prompt` | 0.1.0 | မရှိ | Prompt အကူ: {{var}} template၊ few-shot/chat ဆောက်၊ message budget ဖြတ်။ (needs Zepa >=2.13.0) |
| `dataset` | 0.1.0 | မရှိ | Dataset အကူ: schema စစ်၊ deterministic split၊ dedupe၊ JSONL၊ label count။ (needs Zepa >=2.13.0) |
| `rest` | 0.1.0 | မရှိ | REST အကူ: resource route၊ status၊ error envelope၊ pagination link။ (needs Zepa >=2.13.0) |
| `cors` | 0.1.0 | မရှိ | CORS အကူ: origin policy စစ်၊ header ဆောက်၊ preflight စစ်။ (needs Zepa >=2.13.0) |
| `rss` | 0.1.0 | မရှိ | RSS/Atom အကူ: feed/item XML ဆောက် (escape ပါ)၊ title ထုတ်။ (needs Zepa >=2.13.0) |
| `openapi` | 0.1.0 | မရှိ | OpenAPI အကူ: 3.1 spec ဆောက်၊ path/operation ထည့်၊ validate။ (needs Zepa >=2.13.0) |
| `ios` | 0.1.0 | မရှိ | iOS အကူ: bundle id/version စစ်၊ Info.plist ဆောက်၊ universal link၊ APNs payload။ (needs Zepa >=2.13.0) |
| `push` | 0.1.0 | မရှိ | Push အကူ: FCM/APNs/WebPush payload ဆောက်၊ token စစ်။ ပို့ဖို့ network လို။ (needs Zepa >=2.13.0) |
| `qr` | 0.1.0 | မရှိ | QR payload အကူ: Wi-Fi/vCard/URL/SMS/email/geo payload၊ capacity ခန့်မှန်း။ (needs Zepa >=2.13.0) |
| `modbus` | 0.1.0 | မရှိ | Modbus အကူ: CRC16၊ RTU frame ဆောက်/ဖတ်၊ register decode။ (needs Zepa >=2.13.0) |
| `nmea` | 0.1.0 | မရှိ | NMEA အကူ: checksum ဆောက်/စစ်၊ field ဖတ်၊ GGA/RMC position microdegree။ (needs Zepa >=2.13.0) |
| `ble` | 0.1.0 | မရှိ | BLE အကူ: advertising AD encode/parse (hex)၊ UUID စစ်။ (needs Zepa >=2.13.0) |
| `ota` | 0.1.0 | မရှိ | OTA အကူ: manifest စစ်၊ version နှိုင်း၊ chunk plan၊ SHA-256 စစ်၊ rollback ဆုံးဖြတ်။ (needs Zepa >=2.13.0) |
| `auth` | 0.1.0 | မရှိ | Auth အကူ: password policy၊ salted hash၊ session token၊ RBAC၊ lockout။ (needs Zepa >=2.13.0) |
| `oauth` | 0.1.0 | မရှိ | OAuth အကူ: authorization URL၊ PKCE S256၊ state စစ်၊ token response ဖတ်။ (needs Zepa >=2.13.0) |
| `s3` | 0.1.0 | မရှိ | S3 အကူ: bucket/key စစ်၊ URL ဆောက်၊ key encode၊ multipart plan။ (needs Zepa >=2.13.0) |
| `faker` | 0.1.0 | မရှိ | Faker အကူ: seed နဲ့ deterministic fake name/email/city/company/uuid။ (needs Zepa >=2.13.0) |

## အခြေအနေ အမှန်

- CLI က ဒီ index format ကို resolve လုပ်နိုင်ပြီး artifact SHA-256
  စစ်နိုင်ကာ yanked version ကို ကျော်ပြီး offline cache သုံးနိုင်သည်။
  Checksum များ အစစ်ဖြစ်ပြီး `python3 tools/pack.py --check` ဖြင့်
  ပြန်စစ်နိုင်သည်။
- `zepa search/info/add/remove/clean/publish --dry-run`, `.pkg`
  extraction/import နှင့် default registry URL တို့သည် Zepa
  v2.14.0 release (current latest, Linux + Windows) တွင်ပါပြီး;
  >=2.13.0 package များက ထို binary လိုသည်။ Index signing (`index.json.asc`)
  ကျန်သေးသည် — checksum စစ်ဆေးမှုသာဖြစ်သည်။
  Download count မမှတ်ထားပါ၊ မဆိုထားပါ။
- Package များသည် source သက်သက်ဖြစ်သည်။ **Install script
  လုံးဝ မရှိပါ။**

## Publish လုပ်ခြင်း

Maintainer review လုပ်တဲ့ pull request ဖြင့်။ Pack, checksum,
signing, yank လုပ်ထုံးကို [docs/PUBLISHING_MM.md](docs/PUBLISHING_MM.md)
တွင် ကြည့်ပါ။

## License

MIT။ Package folder တိုင်းမှာ LICENSE ပါပါတယ်။
