# auth

Auth အကူ: argon2id password hashing, password policy, session
token/id, RBAC, lockout။ Official package 0.2.0, MIT,
permission: crypto။ Zepa v2.15+ လိုသည် (argon2id + `random_bytes`
builtin; untrusted/WASM တွင် fail closed)။

```zepa
import "auth"
```

## Password (0.2.0)

- `auth_hash(password)` - password အသစ် သိမ်းရန် တစ်ခုတည်းသော
  နည်း။ Argon2id PHC `$argon2id$v=19$m=19456,t=2,p=1$...`
  (OWASP minimum), hash တိုင်းအတွက် CSPRNG salt အသစ်, salt
  ကိုယ်တိုင် ပေးစရာ မလို။
- `auth_verify(password, stored)` - PHC row သာ; မှားသော /
  ပုံစံပျက်သော / ပြင်ထားသော stored value က `false` ပြန်ပြီး
  raise မလုပ်ပါ။
- `auth_needs_rehash(stored)` / `auth_verify_and_upgrade(password,
  stored)` - အားနည်းသော param အတွက် login တွင် rehash;
  `{valid, upgraded, hash}` ပြန်သည်။
- Legacy 0.1.0 iterated SHA-256 row (salt + rounds column သီးခြား):
  `auth_verify_legacy(password, salt, rounds, expected)` နှင့်
  login အောင်မြင်လျှင် argon2id hash အသစ် UPDATE ရန် ပြန်ပေးသော
  `auth_verify_legacy_and_upgrade(...)`။ `auth_hash_legacy` က
  migration verify အတွက်သာ - password အသစ် မသိမ်းရ။
- `auth_new_session_id()` - CSPRNG session id (random 32 byte,
  base64url); server တွင် `sha256(id)` သာ သိမ်းပါ။

0.1.0 မှ breaking: `auth_hash`/`auth_verify` signature ပြောင်းပြီး
(salt/rounds argument မရှိတော့; ပုံစံဟောင်းက `*_legacy` helper)
Zepa v2.15+ လိုသည်။ Registry က package တစ်ခုလျှင် version
တစ်ခုသာ ထားသဖြင့် index တွင် 0.2.0 က 0.1.0 ကို အစားထိုးသည် -
`auth = "0.2.0"` pin ပါ။
