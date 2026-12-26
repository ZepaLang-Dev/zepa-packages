# datetime

`now`/`utc_now`/`duration_parts` builtin ပေါ်က UTC date/time math။
Official package, version 0.1.0, MIT, permission မလိုပါ။
Value အားလုံး UTC Unix second ဖြစ်သည်; timezone က fixed offset
သာဖြစ်သည် (tz database မဟုတ်)၊ v1 တွင် sub-second မပါပါ။

```zepa
import "datetime"

say datetime_format_iso(datetime_now())
let expiry = datetime_add_days(datetime_now(), 30)
let start = datetime_parse_iso("2026-12-26T17:45:00+06:30")
```

Export များ (`datetime_` prefix): `datetime_now`, `datetime_utc_now`,
`datetime_from_unix` (parts map, weekday 0=Sunday),
`datetime_to_unix`, `datetime_format_iso`, `datetime_parse_iso`,
`datetime_add_seconds`, `datetime_add_days`, `datetime_diff_seconds`,
`datetime_duration_parts`, `datetime_is_leap`, `datetime_days_in_month`။
