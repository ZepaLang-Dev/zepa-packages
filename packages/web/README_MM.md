# web

Zepa Web framework core (ကိုယ်ပိုင် Shape/Action/Screen syntax):
routing, ORM models, migrations, admin, auth, templates, forms,
middleware။ Official package, version 0.3.0, MIT, permission:
crypto။ Zepa v2.15+ လိုသည် (argon2id + http_serve builtin)။
Pure dispatch core ဖြစ်ပြီး `http_serve` builtin ဖြင့် serve ရသည်
(dev server: sequential, TLS မရှိ, keep-alive မရှိ - production
အတွက် reverse proxy ရှေ့ခံပါ)။

```zepa
import "web"
```

## v2.1

ကိုယ်ပိုင် Screen syntax (`{% %}` မဟုတ်): `@{post.title}` escaped,
`@raw{...}`, `@for x in xs`/`@endfor`, `@if`/`@else`/`@endif`,
`@layout`/`@slot`/`@yield`။ `web_shape` field-level expose
(readonly/hide_from_api/api_write/guard), per-route guards
(login/csrf/token), typed params `:id:int`, `web_check` /
`web_routes_table` / `web_test_client`, migration tiers,
ship gate။ FLOW-V2.1.md ကြည့်ပါ။

## v2.2

`api_where` row filter (draft leak ပိတ်), `server_set` field
(session/token ကသာ), `@raw{}` html field သာ + sanitize,
end tag အမည်ခွဲ (bare `@end` reject), `expose: form` =
validation သာ, `ref` on_delete restrict default, Secure cookie
prod သာ, login throttle, token guard header သာ။ FLOW-V2.2.md
ကြည့်ပါ။

## SPA frontend (React / Vue / Inertia / Vite)

`web_frontend` + `web_page(component, props, request, config, manifest)`:
Inertia-compatible page protocol (ပထမအကြိမ် HTML shell +
`data-page`, နောက်အကြိမ်တွေ `X-Inertia` JSON), shared/lazy/
partial props, version ဟောင်း 409, `web_shape_props` (draft
မပေါက်တဲ့ props), Vite dev tags + `web_dev_proxy`, prod asset
tags ကို `.vite/manifest.json` ကနေ, `web_vite_config`,
`web_frontend_check`။ Shape မှာ `expose: [..., "spa"]` ရတယ်။
FRONTEND-INTEGRATION.md ကြည့်ပါ။ Serve/proxy ကို http_serve (v2.15+) ဖြင့် run ရသည်။ Inertia က protocol-compatible
by design, adapter verification (clean-machine npm install +
first visit + POST redirect) pending, Vite dev/HMR က 0.2 feature။

## v2.3 freeze

Auto CRUD conflict = `web_check` error (manual example က custom
`/publish` path), allowlist sanitizer (tag
`p br b i em strong a ul ol li code pre blockquote`, attr
`a[href]`/`code[class]` ပဲ), static serving core
(`web_static_serve`: traversal guard, content type, hashed-asset
immutable cache, etag/304 - http_serve v1 scope), CSRF guard က
`X-CSRF-TOKEN` header လက်ခံ, CORS same-origin default opt-in
exact origin ပဲ (credentialed မှာ `*` ဘယ်တော့မှ မသုံး),
server-side SQLite session (opaque cookie id, login rotate,
logout delete, 14 ရက် expiry), `{{key}}` legacy (0.2.0 deprecated, 0.3.0 တွင် ဖြုတ်ပြီး) +
quote rule, pagination limit 20/100 max cursor envelope,
`web_shape_orm` က Shape ကို orm package model အဖြစ် compile။
FLOW-V2.3.md ကြည့်ပါ။ (သမိုင်းမှတ်ချက်: http_serve နှင့် argon2id
က Zepa v2.15 တွင် ပါပြီး; Inertia adapter verification နှင့် blog
MVP ကျန်သေးသည်။)

## 0.3.0 (Zepa v2.15+)

- **argon2id auth**: `web_password_hash(password)` (salt ကိုယ်တိုင်
  ပေးစရာ မလို; PHC `$argon2id$v=19$m=19456,t=2,p=1$...`, CSPRNG
  salt အသစ်), `web_password_verify` (argon2id row နှင့် legacy
  iterated SHA-256 `salt$hex` row နှစ်မျိုးလုံး),
  `web_password_needs_rehash`, login တွင် rehash အတွက်
  `web_password_verify_and_upgrade`။ `web_password_hash_legacy`
  က migration verify အတွက်သာ - password အသစ် မသိမ်းရ။
  `crypto` permission ကြေညာထားပြီး untrusted/WASM တွင် fail
  closed ဖြစ်သည်။
- **`{{key}}` template syntax ဖြုတ်ပြီး** (0.2.0 တွင် deprecated):
  literal text အဖြစ်သာ ထွက်သည်။ `@{key}` သုံးပါ; `web_render`
  နှင့် screen များက `@{key}` ကို escaped render လုပ်သည်။
  `web_template_warnings` က ကျန်နေသော `{{` ကို ညွှန်ပြသည်။
- Inertia partial-except / external-redirect / query-url helper
  (`web_resolve_props_ex`, `web_external_redirect`) နှင့်
  `web_session_new_id` (CSPRNG session id, `random_bytes`)။
- Breaking: `web_password_hash` တွင် salt argument မရှိတော့,
  `{{key}}` render မလုပ်တော့, Zepa v2.15+ လိုသည်။ Registry က
  package တစ်ခုလျှင် version တစ်ခုသာ ထားသဖြင့် index တွင်
  0.3.0 က 0.2.0 ကို အစားထိုးသည် - `web = "0.3.0"` pin ပါ။
