# semver

Semantic Versioning 2.0.0 parse, compare and requirements.
Official package, version 0.1.0, MIT, no permissions.

```zepa
import "semver"

say semver_compare("1.0.0-alpha", "1.0.0")
say semver_satisfies("2.13.0", ">=2.13.0")
say semver_bump("0.1.0", "minor")
```

Exports (`semver_` prefix): `semver_parse` (full `X.Y.Z` with
optional prerelease/build and leading `v`; partial versions
raise), `semver_is_valid`, `semver_format`, `semver_compare`
(-1/0/1, build metadata ignored, prerelease sorts before the
release), `semver_equal`, `semver_satisfies`, `semver_bump`.

Requirement syntax matches the Zepa CLI resolver: `^`, `~`,
`>=`, `<=`, `>`, `<`, a bare exact version, and comma-separated
clauses for AND (`>=1.2.0, <2.0.0`). Requirement versions may
be partial (`^1`, `~1.2`). There is no `=` or `*` form, same
as the CLI. Prerelease versions compare by the normal ordering;
there is no npm-style prerelease gating.
