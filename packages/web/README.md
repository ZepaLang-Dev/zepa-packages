# web

Django-like web framework core for Zepa: routing, ORM models,
migrations, admin, auth, templates, forms, middleware.
Official package, version 0.2.0, MIT, no permissions.
Pure dispatch core (request map in, response map out); serving
needs the planned http_serve builtin - see DESIGN.md.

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
See FRONTEND-INTEGRATION.md in the framework repo. Serving/proxy
execution still waits for the http_serve builtin. Inertia is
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
14-day expiry), `{{key}}` legacy deprecated + quote rule,
pagination limit 20/100 max with cursor envelope, and
`web_shape_orm` compiling a Shape to the orm package model.
Design frozen: no new surfaces until http_serve + argon2id +
blog MVP + Inertia npm verification. See FLOW-V2.3.md.
