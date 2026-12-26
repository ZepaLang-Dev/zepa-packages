# datetime

UTC date/time math over the `now`/`utc_now`/`duration_parts`
builtins. Official package, version 0.1.0, MIT, no permissions.
All values are Unix seconds in UTC; zones are fixed offsets only
(no tz database), and there is no sub-second field in v1.

```zepa
import "datetime"

say datetime_format_iso(datetime_now())
let expiry = datetime_add_days(datetime_now(), 30)
let start = datetime_parse_iso("2026-12-26T17:45:00+06:30")
```

Exports (`datetime_` prefix): `datetime_now`, `datetime_utc_now`,
`datetime_from_unix` (parts map, weekday 0=Sunday),
`datetime_to_unix` (range-checked), `datetime_format_iso`,
`datetime_parse_iso` (`YYYY-MM-DD`, optional `THH:MM:SS`, `Z` or
`±HH:MM`; fractional seconds not accepted), `datetime_add_seconds`,
`datetime_add_days`, `datetime_diff_seconds`,
`datetime_duration_parts`, `datetime_is_leap`,
`datetime_days_in_month`.
