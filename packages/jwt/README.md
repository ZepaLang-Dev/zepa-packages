# jwt

JWT HS256 sign/verify over guest crypto builtins. Requires Zepa with
crypto builtins (master / next release after v2.12.0). No permissions.

```zepa
import "jwt"
let token = jwt_sign({"sub": "123", "exp": 2000000000}, secret)
let payload = jwt_verify(token, secret, now_unix_seconds)
```

Fail-closed: only `alg=HS256`, constant-time signature check before
claims are trusted, `exp`/`nbf` checked. Secret must be ≥32 random
bytes from env/secret store — never commit it.
`jwt_decode_unverified` is for debugging only, never auth decisions.
