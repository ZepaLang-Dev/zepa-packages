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
| `json` | 0.1.0 | none | Safe decode, dotted path lookup, merge, pretty print |
| `log` | 0.1.0 | none | Leveled structured logging, text and JSON lines |
| `test` | 0.1.0 | none | Assertion helpers and a small case runner |

## Honest status

- The CLI already resolves this index format, verifies artifact
  SHA-256 checksums, skips yanked versions, and caches artifacts
  offline. Artifact checksums here are real and reproducible:
  `python3 tools/pack.py --check`.
- `zepa add` resolving/installing in one step, extracting `.pkg`
  artifacts so packages are importable, and a baked-in default
  registry URL are CLI work still landing. Until then, vendor a
  package folder or use a path dependency. No download counts are
  tracked or claimed.
- Packages are source only. **No install scripts, ever.**

## Publishing

Maintainer-reviewed pull requests. See
[docs/PUBLISHING_EN.md](docs/PUBLISHING_EN.md) for the pack,
checksum, signing, and yank procedure, and
[CONTRIBUTING.md](CONTRIBUTING.md) for name and permission rules.

## License

MIT. Each package folder carries its own LICENSE file.
