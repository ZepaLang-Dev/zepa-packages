# zepa-packages

Package ecosystem plan and registry design for the [Zepa programming language](https://github.com/hidecard/zepa), maintained under the ZepaLang-Dev organization.

> Status: plan prepared 2026-12-20. No registry is live yet. This repo holds the design, reproducibility requirements, and package index format before implementation.

## Goals

```bash
zepa init
zepa add <package>
zepa check
zepa build
zepa test
zepa lock
```

This workflow must succeed repeatedly in a clean environment, offline after first fetch, with deterministic results.

## Design requirements

- `zepa.toml` validation complete (name, version, dependencies, permissions)
- `zepa.lock` deterministic: same inputs → byte-identical lock, declaration order independent
- Dependency resolution reproducible; version conflicts reported clearly
- Offline build support (cache hit works, cache miss fails loudly)
- Checksum verification; tampered cache rejected
- Malicious package protection: permission manifest (file/network/process), no install scripts by default
- Reproducible build verification

## Known gaps (from 2026-12-20 audit, base master 5420fce)

- Resolver is greedy, no backtracking — solvable constraint sets can fail as conflicts
- `ZEPA_OFFLINE=0` still counts as offline (env presence check)
- `zepa build` is validation only, produces no artifact yet
- `zepa remove` / `zepa clean` not implemented
- `zepa init` name always `hello-zepa`

Full audit: see zepa repo `verify_package_reproducibility.sh` gate (~35 checks: workflow, lockfile, local path deps, file-index registry).

## Package index format (draft)

- File-based index first (no server required), network registry later
- Each entry: name, version, checksum (SHA-256), yanked flag, dependencies, permissions
- Yanked highest version is skipped during resolution

## Roadmap

1. Backtracking resolver
2. Build artifact output
3. `zepa remove` / `zepa clean`
4. First-party packages: string utils, collections, JSON, HTTP client, SQLite, testing
5. Public registry

## License

MIT
