# validate

Input checks for forms and APIs. Official package, version
0.1.0, MIT, no permissions. These are pragmatic shape checks,
not proof that an address, mailbox or phone number exists.

```zepa
import "validate"

say validate_email("smith@example.com")
say validate_normalize_phone_mm("09123456789")
say validate_required({"name": "Smith"}, ["name", "city"])
```

Exports (`validate_` prefix): `validate_email`, `validate_url`
(http/https, dotted host or localhost), `validate_phone_mm`
(Myanmar mobile, `09...` or `+959...`), `validate_normalize_phone_mm`
(canonical `+959...`, raises on invalid), `validate_slug`,
`validate_slugify` (ASCII only — non-ASCII text is dropped and
can produce `""`), `validate_uuid` (canonical shape; version/
variant nibbles not enforced), `validate_hex_color`,
`validate_ipv4`, `validate_username` (lowercase canonical),
`validate_password_strength` (0-4 UI meter guide, not a
security guarantee), `validate_required` (missing field names
in the order given).
