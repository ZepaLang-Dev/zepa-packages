# jwt

Guest crypto builtins ပေါ်က JWT HS256 sign/verify။ v2.12.0 နောက် release
လိုတယ်။ Permission မလို။

Fail-closed: `alg=HS256` ပဲ၊ signature constant-time စစ်ပြီးမှ claims ယုံတယ်၊
`exp`/`nbf` စစ်တယ်။ Secret ≥32 random bytes၊ commit မလုပ်ပါနဲ့။
