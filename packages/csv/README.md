# csv

RFC 4180 CSV parse/write. Official package, version 0.1.0, MIT,
no permissions: text in, rows out — callers read/write files
themselves, so no filesystem grant is needed. Cells are text.

```zepa
import "csv"

let records = csv_parse_maps("name,age\nSmith,30\n")
say records[0]["name"]
say csv_encode([["name", "note"], ["Smith", "a,b"]])
```

Exports (`csv_` prefix): `csv_parse` (quoted commas, doubled
quotes, quoted newlines, CRLF/LF; unterminated quote raises),
`csv_parse_maps` (header row; short rows padded, wide rows raise),
`csv_escape`, `csv_encode`, `csv_encode_maps` (explicit header
order, missing keys become empty).
