# csv

RFC 4180 CSV parse/write။ Official package, version 0.1.0, MIT,
permission မလိုပါ: စာသားဝင်၊ row ထွက် — file ကို caller ကိုယ်တိုင်
ဖတ်/ရေးရသဖြင့် filesystem grant မလိုပါ။ Cell အားလုံး text ဖြစ်သည်။

```zepa
import "csv"

let records = csv_parse_maps("name,age\nSmith,30\n")
say records[0]["name"]
say csv_encode([["name", "note"], ["Smith", "a,b"]])
```

Export များ (`csv_` prefix): `csv_parse` (quoted comma, doubled
quote, quoted newline, CRLF/LF), `csv_parse_maps`, `csv_escape`,
`csv_encode`, `csv_encode_maps`။
