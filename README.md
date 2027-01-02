# zepa-packages

Official package registry for the [Zepa programming language](https://github.com/hidecard/zepa) (.zp), maintained by ZepaLang-Dev.

[မြန်မာဘာသာ](README_MM.md)

## What this is

A **static registry**: plain files served by GitHub Pages, no server.

- [`index.json`](index.json) — the package index the Zepa CLI reads
  (`https://zepalang-dev.github.io/zepa-packages/index.json`)
- [`index.json.sha256`](index.json.sha256) — detached checksum of the index
- [`templates/index.json`](templates/index.json) — template index
  (bundled templates today; `registry:` templates next)
- [`packages/`](packages/) — official package sources and artifacts
- [`schema/`](schema/) — JSON Schemas for both indexes
- [`tools/`](tools/) — deterministic packer and validator (stdlib Python)

## Official packages (79 live)

Registry live: **79 packages** (`web` 0.3.0, needs Zepa >= 2.15; `auth` 0.2.0, Argon2id; the other 77 at 0.1.0), install with `zepa add <name>` on Zepa v2.15.0 (Linux + Windows; macOS pending). Index signing is pending — SHA-256 checksum verification only.

| Package | Version | Permissions | What it does |
| --- | --- | --- | --- |
| `csv` | 0.1.0 | none | RFC 4180 parse/write, header maps (needs Zepa >=2.13.0) |
| `datetime` | 0.1.0 | none | UTC ISO-8601 parse/format, add/diff (needs Zepa >=2.13.0) |
| `env` | 0.1.0 | env | Typed env config, .env text parse (needs Zepa >=2.13.0) |
| `http` | 0.1.0 | network | Client get/post/JSON, query strings (needs Zepa >=2.13.0) |
| `json` | 0.1.0 | none | Safe decode, dotted path lookup, merge, pretty print |
| `jwt` | 0.1.0 | none | HS256 sign/verify (needs Zepa >=2.13.0) |
| `log` | 0.1.0 | none | Leveled structured logging, text and JSON lines |
| `markdown` | 0.1.0 | none | Builders with escaping, headings/links, safe HTML render (needs Zepa >=2.13.0) |
| `semver` | 0.1.0 | none | Semver parse/compare/bump, CLI-style requirements (needs Zepa >=2.13.0) |
| `sqlite` | 0.1.0 | filesystem:write | SQLite helpers (needs Zepa >=2.13.0) |
| `test` | 0.1.0 | none | Assertion helpers and a small case runner |
| `url` | 0.1.0 | none | URL parse/build, query strings, origin (needs Zepa >=2.13.0) |
| `validate` | 0.1.0 | none | Email/URL/Myanmar mobile/slug/UUID checks (needs Zepa >=2.13.0) |
| `path` | 0.1.0 | none | Path text join/basename/dirname/extension/normalize (needs Zepa >=2.13.0) |
| `money` | 0.1.0 | none | Minor-unit parse/format/add/sub/split (needs Zepa >=2.13.0) |
| `color` | 0.1.0 | none | Hex/RGB parse/mix/lighten/darken/luminance (needs Zepa >=2.13.0) |
| `text` | 0.1.0 | none | Text helpers: pad, repeat, reverse, truncate, title, case conversion, wrap. (needs Zepa >=2.13.0) |
| `collections` | 0.1.0 | none | List/map/set helpers: sort, unique, chunk, zip, pick/omit, set operations. (needs Zepa >=2.13.0) |
| `math` | 0.1.0 | none | Integer math: clamp, gcd/lcm, pow, prime, factorial, percent permille. (needs Zepa >=2.13.0) |
| `stats` | 0.1.0 | none | Statistics over integer lists: mean, median, mode, variance, percentile. (needs Zepa >=2.13.0) |
| `encoding` | 0.1.0 | none | Encoding/hash helpers: hex, base64url, SHA-256, HMAC, deterministic UUID. (needs Zepa >=2.13.0) |
| `ini` | 0.1.0 | none | INI config text parse/encode: sections, key=value, comments. (needs Zepa >=2.13.0) |
| `template` | 0.1.0 | none | Tiny {{key}} template render + HTML escaping. No code execution. (needs Zepa >=2.13.0) |
| `glob` | 0.1.0 | none | Glob matching: * ? and character-free patterns, match_any. (needs Zepa >=2.13.0) |
| `mime` | 0.1.0 | none | MIME type by file extension + category checks. Text only. (needs Zepa >=2.13.0) |
| `toml` | 0.1.0 | none | TOML subset parse/encode: sections, strings, integers, booleans, string lists. (needs Zepa >=2.13.0) |
| `yaml` | 0.1.0 | none | YAML subset parse/encode: nested maps by indent, lists, scalars. (needs Zepa >=2.13.0) |
| `xml` | 0.1.0 | none | XML subset: escape, element builder, simple parse to maps. (needs Zepa >=2.13.0) |
| `html` | 0.1.0 | none | HTML helpers: escape, builders, strip tags. (needs Zepa >=2.13.0) |
| `diff` | 0.1.0 | none | Line diff (LCS): unified-style output and similarity permille. (needs Zepa >=2.13.0) |
| `pagination` | 0.1.0 | none | Pagination: page slice, meta, page window. (needs Zepa >=2.13.0) |
| `cache` | 0.1.0 | none | LRU cache as pure data: get/put/evict, capacity bound. (needs Zepa >=2.13.0) |
| `queue` | 0.1.0 | none | Queue and stack as pure data. (needs Zepa >=2.13.0) |
| `retry` | 0.1.0 | none | Retry backoff schedules: exponential, capped, deterministic jitter. (needs Zepa >=2.13.0) |
| `geo` | 0.1.0 | none | Geo helpers in microdegrees: distance approx, bbox, midpoint. (needs Zepa >=2.13.0) |
| `phone` | 0.1.0 | none | Myanmar phone normalize/format/operator prefix, international form. (needs Zepa >=2.13.0) |
| `i18n` | 0.1.0 | none | i18n helpers: message format, plural rules EN/MM, number grouping. (needs Zepa >=2.13.0) |
| `units` | 0.1.0 | none | Units: bytes/duration/length format+parse, temperature permille. (needs Zepa >=2.13.0) |
| `slug` | 0.1.0 | none | Slugify, slug check, unique slug. (needs Zepa >=2.13.0) |
| `password` | 0.1.0 | none | Password strength and policy checks. Generation needs CSPRNG (not included). (needs Zepa >=2.13.0) |
| `cookies` | 0.1.0 | none | Cookie header parse/build and Set-Cookie builder. (needs Zepa >=2.13.0) |
| `headers` | 0.1.0 | none | HTTP headers: case-insensitive map, parse/encode text block. (needs Zepa >=2.13.0) |
| `router` | 0.1.0 | none | Path router: /users/:id pattern match and path building. (needs Zepa >=2.13.0) |
| `cron` | 0.1.0 | none | Cron expression parse/match/next minute (5 fields). (needs Zepa >=2.13.0) |
| `cli` | 0.1.0 | none | CLI argument parsing over a list: flags, values, positionals, help. (needs Zepa >=2.13.0) |
| `terminal` | 0.1.0 | none | Terminal ANSI colors/styles, strip, visible width pad. (needs Zepa >=2.13.0) |
| `ai` | 0.1.0 | none | AI helpers: token estimate, text chunking, chat messages, embedding cosine/top-k (integer permille). (needs Zepa >=2.13.0) |
| `ml` | 0.1.0 | none | Machine-learning metrics: accuracy/precision/recall/F1 permille, confusion, split, normalize. (needs Zepa >=2.13.0) |
| `nlp` | 0.1.0 | none | NLP helpers: tokenize, word frequency, top words, stopwords, simple sentiment. (needs Zepa >=2.13.0) |
| `seo` | 0.1.0 | none | Web SEO helpers: meta/OpenGraph tags, robots.txt, sitemap.xml, slug. (needs Zepa >=2.13.0) |
| `webhook` | 0.1.0 | none | Webhook helpers: HMAC-SHA256 sign/verify payloads, event envelope. (needs Zepa >=2.13.0) |
| `android` | 0.1.0 | none | Android helpers: dp/px, version code, permission names, deep links, FCM payload. (needs Zepa >=2.13.0) |
| `iot` | 0.1.0 | none | IoT helpers: temperature x10, sensor ranges/alerts, telemetry, battery percent. (needs Zepa >=2.13.0) |
| `mqtt` | 0.1.0 | none | MQTT helpers: topic build/validate, +/# wildcard match, QoS, message envelope. (needs Zepa >=2.13.0) |
| `geojson` | 0.1.0 | none | GeoJSON helpers: scaled-integer points/features/collections, bbox, validation. (needs Zepa >=2.13.0) |
| `web` | 0.3.0 | crypto | Zepa Web framework core: Shape/Action/Screen, routing, ORM/migrations, admin, argon2id auth/session/CSRF, templates, forms, Inertia (needs Zepa >=2.15.0) |
| `mongodb` | 0.1.0 | none | MongoDB pure builders: connection URI, filter/update documents, aggregation pipeline, index spec, BSON-ish JSON. No driver yet. (needs Zepa >=2.13.0) |
| `mysql` | 0.1.0 | none | MySQL dialect SQL builder: DSN, placeholders, quoting, DDL, upsert. No driver yet. (needs Zepa >=2.13.0) |
| `orm` | 0.1.0 | none | Pure SQL builder: models, relations, querysets, additive migrations; ? binds only. (needs Zepa >=2.13.0) |
| `postgres` | 0.1.0 | none | PostgreSQL dialect SQL builder: DSN, placeholders, quoting, DDL, upsert. No driver yet. (needs Zepa >=2.13.0) |
| `redis` | 0.1.0 | none | Redis RESP2 protocol encode/decode and command builders. No TCP builtin yet: pure text, no socket. (needs Zepa >=2.13.0) |
| `rag` | 0.1.0 | none | RAG helpers: document chunking with ids, keyword retrieval scoring (permille), cited context building. (needs Zepa >=2.13.0) |
| `prompt` | 0.1.0 | none | Prompt helpers: strict {{var}} templates, few-shot/chat building, message budget trimming. (needs Zepa >=2.13.0) |
| `dataset` | 0.1.0 | none | Dataset helpers: schema validation, deterministic split, dedupe, JSONL encode/decode, label counts. (needs Zepa >=2.13.0) |
| `rest` | 0.1.0 | none | REST helpers: resource route table, status text, error envelope, content negotiation, pagination links. (needs Zepa >=2.13.0) |
| `cors` | 0.1.0 | none | CORS helpers: origin policy check, response headers, preflight validation. Fail-closed by default. (needs Zepa >=2.13.0) |
| `rss` | 0.1.0 | none | RSS/Atom helpers: feed and item XML building with escaping, item counting and title extraction. (needs Zepa >=2.13.0) |
| `openapi` | 0.1.0 | none | OpenAPI helpers: 3.1 spec skeleton, path/operation building, required-field validation, JSON output. (needs Zepa >=2.13.0) |
| `ios` | 0.1.0 | none | iOS helpers: bundle id and version checks, Info.plist building, universal links, APNs payload. (needs Zepa >=2.13.0) |
| `push` | 0.1.0 | none | Push helpers: FCM/APNs/WebPush payload builders and token validation. Sending needs a network driver. (needs Zepa >=2.13.0) |
| `qr` | 0.1.0 | none | QR payload helpers: Wi-Fi/vCard/URL/SMS/email/geo payload text and capacity estimate. Matrix rendering not included. (needs Zepa >=2.13.0) |
| `modbus` | 0.1.0 | none | Modbus helpers: CRC16, RTU read-frame building/parsing over byte lists, register decoding. (needs Zepa >=2.13.0) |
| `nmea` | 0.1.0 | none | NMEA helpers: sentence checksum build/verify, field parsing, GGA/RMC position to microdegrees. (needs Zepa >=2.13.0) |
| `ble` | 0.1.0 | none | BLE helpers: advertising AD structure encode/parse as hex, UUID validation, service data. (needs Zepa >=2.13.0) |
| `ota` | 0.1.0 | none | OTA helpers: update manifest validation, version compare, chunk plan, SHA-256 verify, rollback decision. (needs Zepa >=2.13.0) |
| `auth` | 0.2.0 | crypto | Auth helpers: argon2id password hashing with legacy verify-and-upgrade, password policy, session tokens/ids, RBAC, lockout (needs Zepa >=2.15.0) |
| `oauth` | 0.1.0 | none | OAuth helpers: authorization URL, PKCE verifier/challenge (S256), state check, token response parsing. (needs Zepa >=2.13.0) |
| `s3` | 0.1.0 | none | S3 helpers: bucket/key validation, URL building, key encoding, multipart part plan, ETag compare. (needs Zepa >=2.13.0) |
| `faker` | 0.1.0 | none | Faker helpers: deterministic seeded fake names (incl. Myanmar), email, city, company, uuid, numbers. (needs Zepa >=2.13.0) |

## Honest status

- The CLI already resolves this index format, verifies artifact
  SHA-256 checksums, skips yanked versions, and caches artifacts
  offline. Artifact checksums here are real and reproducible:
  `python3 tools/pack.py --check`.
- `zepa search/info/add/remove/clean/publish --dry-run`, `.pkg`
  extraction/import, and the baked-in default registry URL are on
  the Zepa v2.15.0 release (current latest, Linux + Windows only; macOS pending); packages
  marked >=2.15.0 need that binary; others need >=2.13.0. Index signing
  (`index.json.asc`) is still pending — checksum verification only.
  No download counts are tracked or claimed.
- Packages are source only. **No install scripts, ever.**

## Publishing

Maintainer-reviewed pull requests. See
[docs/PUBLISHING_EN.md](docs/PUBLISHING_EN.md) for the pack,
checksum, signing, and yank procedure, and
[CONTRIBUTING.md](CONTRIBUTING.md) for name and permission rules.

## License

MIT. Each package folder carries its own LICENSE file.
