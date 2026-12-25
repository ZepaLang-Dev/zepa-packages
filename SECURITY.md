# Security policy

- Packages are source only; nothing executes at add/install time.
  There are no install scripts, ever.
- Every artifact carries a SHA-256 checksum in `index.json` and in
  its `metadata.json`. Published versions are immutable: a fix is a
  new patch version. Yanked versions stay fetchable for existing
  lockfiles but are skipped by new resolution.
- Permissions are declared per package in the index and checked by
  `tools/validate.py` against capability builtins used in source.
- Report a malicious or impersonating package by opening an issue
  in this repository with the package name and version. Maintainers
  can yank first and investigate after.
- Index signing: see docs/PUBLISHING_EN.md. Current CLI builds
  verify artifact checksums; index signature verification is CLI
  work still landing, and this repo does not claim otherwise.
