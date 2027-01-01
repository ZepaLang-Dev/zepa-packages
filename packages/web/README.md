# web

Zepa Web framework core (own Shape/Action/Screen syntax):
routing, ORM models, migrations, admin, auth, templates, forms,
middleware. Official package, version 0.3.0, MIT, permission:
crypto. Needs Zepa v2.15+ (argon2id + http_serve builtins).
Pure dispatch core (request map in, response map out); serve it
with the `http_serve` builtin (dev server: sequential, no TLS,
no keep-alive - reverse proxy in front for production).

```zepa
import "web"
```

## v2.1

Own Screen syntax (not `{% %}`): `@{post.title}` escaped,
`@raw{...}`, `@for x in xs`/`@endfor`, `@if`/`@else`/`@endif`,
`@layout`/`@slot`/`@yield`. Field-level expose via `web_shape`
(readonly/hide_from_api/api_write/guard), per-route guards
(login/csrf/token), typed params `:id:int`, `web_check` /
`web_routes_table` / `web_test_client`, migration tiers,
ship gate. See FLOW-V2.1.md in the framework repo.

## v2.2

`api_where` row filter (draft leak closed), `server_set` fields
(session/token only), `@raw{}` html-fields-only + sanitized,
distinct end tags (bare `@end` rejected), `expose: form` =
validation only, `ref` on_delete restrict default, Secure cookie
prod-only, login throttle, token guard header-only. See
FLOW-V2.2.md in the framework repo.

## SPA frontend (React / Vue / Inertia / Vite)

`web_frontend` + `web_page(component, props, request, config, manifest)`:
Inertia-compatible page protocol (first visit HTML shell with
`data-page`, later visits `X-Inertia` JSON), shared/lazy/partial
props, stale-version 409, `web_shape_props` (draft-safe props),
Vite dev tags + `web_dev_proxy` decisions, prod asset tags from
`.vite/manifest.json`, `web_vite_config` generator,
`web_frontend_check`. Shapes may `expose: [..., "spa"]`.
See FRONTEND-INTEGRATION.md in the framework repo. Serving/proxy execution runs through http_serve (v2.15+). Inertia is
protocol-compatible by design; adapter verification (clean-machine
npm install + first visit + POST redirect) is pending, and Vite
dev/HMR is a 0.2 feature.

## v2.3 freeze

Auto CRUD conflict = `web_check` error (manual example uses a
custom `/publish` path), allowlist sanitizer (tags
`p br b i em strong a ul ol li code pre blockquote`, attrs
`a[href]`/`code[class]` only), static serving core
(`web_static_serve`: traversal guard, content type, hashed-asset
immutable cache, etag/304 - http_serve v1 scope), CSRF guard
accepts `X-CSRF-TOKEN` header, CORS same-origin default with
opt-in exact origins (never `*` with credentials), server-side
SQLite sessions (opaque cookie id, login rotate, logout delete,
14-day expiry), `{{key}}` legacy (deprecated in 0.2.0, removed in 0.3.0) + quote rule,
pagination limit 20/100 max with cursor envelope, and
`web_shape_orm` compiling a Shape to the orm package model.
See FLOW-V2.3.md. (Historical freeze note: http_serve and
argon2id landed in Zepa v2.15; Inertia adapter verification and
the blog MVP remain open.)

## 0.3.0 (Zepa v2.15+)

- **argon2id auth**: `web_password_hash(password)` (no caller salt;
  PHC `$argon2id$v=19$m=19456,t=2,p=1$...`, fresh CSPRNG salt),
  `web_password_verify` (argon2id rows and legacy iterated
  SHA-256 `salt$hex` rows), `web_password_needs_rehash`, and
  `web_password_verify_and_upgrade` for rehash-on-login.
  `web_password_hash_legacy` is verify-only migration support -
  never store a new password with it. Declares the `crypto`
  permission; untrusted/WASM builds fail closed.
- **`{{key}}` template syntax removed** (deprecated in 0.2.0): it
  passes through as literal text. Use `@{key}`; `web_render` and
  screens render `@{key}` escaped. `web_template_warnings` flags
  leftover `{{` for migration.
- Inertia partial-except / external-redirect / query-url helpers
  (`web_resolve_props_ex`, `web_external_redirect`) and
  `web_session_new_id` (CSPRNG session ids via `random_bytes`).
- Breaking: `web_password_hash` lost its salt argument, `{{key}}`
  no longer renders, and the package now needs Zepa v2.15+.
  Registry keeps one version per package, so 0.3.0 replaces
  0.2.0 in the index - pin `web = "0.3.0"`.
