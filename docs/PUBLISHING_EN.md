# Publishing procedure

## Layout served by GitHub Pages

```
index.json
index.json.sha256
index.json.asc                 (detached GPG signature, maintainer step)
schema/index.schema.json
schema/templates.schema.json
templates/index.json
packages/<name>/               (source: zepa.toml, src/, tests/, READMEs)
packages/<name>/<version>/metadata.json
packages/<name>/<version>/<name>-<version>.pkg
```

Pages source: `main` branch, root folder. Canonical index URL:
`https://zepalang-dev.github.io/zepa-packages/index.json`.

## Index format

The CLI reads `packages[]` entries with `name`, `version`,
`source`, `checksum`, `yanked`, `dependencies` and ignores other
fields, so description/license/permissions/keywords ride along for
search and review. `checksum` is **bare lowercase SHA-256 hex** —
a `sha256:` prefix is rejected by the client. Entries are sorted
by name and version; duplicate name+version is rejected.

## Pack and checksum

A `.pkg` is an uncompressed ustar tar: sorted entries, zeroed
mtime/uid/gid, mode 0644, one top folder `<name>-<version>/`,
containing LICENSE, README.md, README_MM.md, src/main.zp,
tests/main_test.zp, zepa.toml.

```sh
python3 tools/pack.py          # rebuild .pkg, metadata.json, index
python3 tools/pack.py --check  # committed bytes match source
python3 tools/validate.py      # schema shape, checksums, permissions
```

`pack.py` rewrites each `metadata.json` (entry fields plus artifact
name, format, and per-file SHA-256), `index.json`, and
`index.json.sha256`. Bump the version and `GENERATED` in
`tools/pack.py` for a release. Published versions are immutable.

## Signing

Current status (2026-12-31): signing is **pending** — no `index.json.asc` is published yet; SHA-256 checksum verification only. The procedure below is for when the maintainer signing key is ready.

Maintainer step, after packing, with the Zepa release signing key
(fingerprint `19FE3F5143F57EE78D7F5CC976717B15611204BC`, the same key
as the v2.12.0 release artifacts):

```sh
gpg --detach-sign --armor --output index.json.asc index.json
gpg --verify index.json.asc index.json
sha256sum --check index.json.sha256
```

Honest boundary: current CLI builds verify **artifact** checksums
on download and cache reuse. They do not yet verify
`index.json.asc` (the only index-signature code today is an
HMAC shared-secret helper, which does not fit a public registry).
Until CLI verification lands, the signature lets humans and CI
verify the index out of band; do not claim the client checks it.
Key rotation: publish the new fingerprint here and in the language
repo release notes before signing with it; keep the old signature
verifiable for one release cycle.

## Yank

Flip `yanked` to `true` in `index.json` (and the matching
`metadata.json`), re-run the checksum and signing steps, never
delete the artifact. Existing lockfiles keep resolving; new
resolution skips the version.

## Templates

`templates/index.json` lists the four bundled templates
(hello/cli/api/library, version = the CLI release that bundles
them). Registry templates will add `checksum` and `source`
pointing at a `.pkg` here once `zepa new registry:<name>` fetch
and verification land in the CLI. Zepa Studio reads the same file
for its gallery.
