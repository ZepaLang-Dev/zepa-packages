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

## Official packages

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

## Honest status

- The CLI already resolves this index format, verifies artifact
  SHA-256 checksums, skips yanked versions, and caches artifacts
  offline. Artifact checksums here are real and reproducible:
  `python3 tools/pack.py --check`.
- `zepa search/info/add/remove/clean/publish --dry-run`, `.pkg`
  extraction/import, and the baked-in default registry URL are on
  Zepa master and ship in the next release after v2.12.0; packages
  marked >=2.13.0 need that binary. Index signing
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
