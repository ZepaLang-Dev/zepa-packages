# web

Zepa အတွက် Django-like web framework core: routing, ORM models,
migrations, admin, auth, templates, forms, middleware.
Official package, version 0.2.0, MIT, permission မရှိ။
Pure dispatch core ဖြစ်ပြီး server အတွက် http_serve builtin လိုသေးသည်။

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
FRONTEND-INTEGRATION.md ကြည့်ပါ။ Serve/proxy အစစ်က
http_serve builtin စောင့်နေဆဲ။ Inertia က protocol-compatible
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
logout delete, 14 ရက် expiry), `{{key}}` legacy deprecated +
quote rule, pagination limit 20/100 max cursor envelope,
`web_shape_orm` က Shape ကို orm package model အဖြစ် compile။
Design freeze: http_serve + argon2id + blog MVP + Inertia npm
verification မပြီးမချင်း surface အသစ် မပေါင်း။ FLOW-V2.3.md ကြည့်ပါ။
