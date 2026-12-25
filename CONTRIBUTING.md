# Contributing a package

1. Names: lowercase `[a-z][a-z0-9-]*`, 2-64 chars. Reserved:
   `zepa`, `std`, `core`, `official`, the official package names,
   and template names. No impersonation (`json-official` is rejected).
2. Layout: `packages/<name>/` with `zepa.toml`, `src/main.zp`,
   `tests/main_test.zp`, `README.md`, `README_MM.md`, `LICENSE`.
   Exported functions carry a `<name>_` prefix because imported
   names are flat in Zepa today.
3. Permissions: declare the minimum in the index entry. The
   validator scans source for capability builtins (`env`,
   `network`, `filesystem:read`, `filesystem:write`, `process`).
   Undeclared capability use is rejected.
4. No install scripts. Source only.
5. Pack deterministically and validate before opening the PR:

   ```sh
   python3 tools/pack.py
   python3 tools/validate.py
   ```

6. Versions are immutable once merged. Fixes ship as a new patch
   version; yanking flips `yanked` to true and never deletes files.

Good first contributions: Myanmar README translations, examples,
and edge-case tests for the official packages.
