# auth

Auth helpers: argon2id password hashing, password policy, session
tokens/ids, RBAC checks, lockout decision. Official package,
version 0.2.0, MIT, permission: crypto. Needs Zepa v2.15+
(argon2id + `random_bytes` builtins; untrusted/WASM fail closed).

```zepa
import "auth"
```

## Passwords (0.2.0)

- `auth_hash(password)` - the only way to store a new password.
  Argon2id PHC `$argon2id$v=19$m=19456,t=2,p=1$...` (OWASP
  minimum), fresh CSPRNG salt per hash, no caller salt.
- `auth_verify(password, stored)` - PHC rows only; wrong,
  malformed, or tampered stored values return `false`, never
  raise.
- `auth_needs_rehash(stored)` / `auth_verify_and_upgrade(password,
  stored)` - rehash-on-login for weak/old params; returns
  `{valid, upgraded, hash}`.
- Legacy 0.1.0 iterated SHA-256 rows (salt + rounds in separate
  columns): `auth_verify_legacy(password, salt, rounds, expected)`
  and `auth_verify_legacy_and_upgrade(...)`, which hands back a
  fresh argon2id hash to UPDATE on successful login.
  `auth_hash_legacy` is verify-only migration support - never
  store a new password with it.
- `auth_new_session_id()` - CSPRNG session id (32 random bytes,
  base64url); store only `sha256(id)` server-side.

Breaking from 0.1.0: `auth_hash`/`auth_verify` changed signature
(salt/rounds arguments gone; old forms are the `*_legacy`
helpers) and the package now needs Zepa v2.15+. Registry keeps
one version per package, so 0.2.0 replaces 0.1.0 in the index -
pin `auth = "0.2.0"`.
