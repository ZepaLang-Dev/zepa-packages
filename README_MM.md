# zepa-packages

[Zepa programming language](https://github.com/hidecard/zepa) (.zp)
အတွက် official package registry, ZepaLang-Dev က ထိန်းသိမ်းသည်။

[English](README.md)

## ဒါ ဘာလဲ

**Static registry** ဖြစ်ပါတယ်: GitHub Pages က serve လုပ်တဲ့
file သက်သက်၊ server မလိုပါ။

- [`index.json`](index.json) — Zepa CLI ဖတ်တဲ့ package index
- [`index.json.sha256`](index.json.sha256) — index ရဲ့ checksum
- [`templates/index.json`](templates/index.json) — template index
- [`packages/`](packages/) — official package source နှင့် artifact
- [`schema/`](schema/) — index နှစ်ခုရဲ့ JSON Schema
- [`tools/`](tools/) — deterministic packer နှင့် validator

## Official packages

| Package | Version | Permission | လုပ်ဆောင်ချက် |
| --- | --- | --- | --- |
| `csv` | 0.1.0 | မရှိ | RFC 4180 parse/write (Zepa >=2.13.0 လို) |
| `datetime` | 0.1.0 | မရှိ | UTC ISO-8601 parse/format (Zepa >=2.13.0 လို) |
| `env` | 0.1.0 | env | Typed env config, .env parse (Zepa >=2.13.0 လို) |
| `http` | 0.1.0 | network | Client get/post/JSON (Zepa >=2.13.0 လို) |
| `json` | 0.1.0 | မရှိ | Safe decode, path lookup, merge, pretty print |
| `jwt` | 0.1.0 | မရှိ | HS256 sign/verify (Zepa >=2.13.0 လို) |
| `log` | 0.1.0 | မရှိ | Level ပါ structured logging |
| `markdown` | 0.1.0 | မရှိ | Builder + escape, headings/links, safe HTML render (Zepa >=2.13.0 လို) |
| `semver` | 0.1.0 | မရှိ | Semver parse/compare/bump, requirement စစ်ဆေးခြင်း (Zepa >=2.13.0 လို) |
| `sqlite` | 0.1.0 | filesystem:write | SQLite helper (Zepa >=2.13.0 လို) |
| `test` | 0.1.0 | မရှိ | Assertion helper နှင့် case runner |
| `url` | 0.1.0 | မရှိ | URL parse/build, query string, origin (Zepa >=2.13.0 လို) |
| `validate` | 0.1.0 | မရှိ | Email/URL/မြန်မာ mobile/slug/UUID စစ်ဆေးခြင်း (Zepa >=2.13.0 လို) |
| `path` | 0.1.0 | မရှိ | Path text helpers (Zepa >=2.13.0 လို) |
| `money` | 0.1.0 | မရှိ | Minor-unit money helpers (Zepa >=2.13.0 လို) |
| `color` | 0.1.0 | မရှိ | Hex/RGB color helpers (Zepa >=2.13.0 လို) |

## အခြေအနေ အမှန်

- CLI က ဒီ index format ကို resolve လုပ်နိုင်ပြီး artifact SHA-256
  စစ်နိုင်ကာ yanked version ကို ကျော်ပြီး offline cache သုံးနိုင်သည်။
  Checksum များ အစစ်ဖြစ်ပြီး `python3 tools/pack.py --check` ဖြင့်
  ပြန်စစ်နိုင်သည်။
- `zepa search/info/add/remove/clean/publish --dry-run`, `.pkg`
  extraction/import နှင့် default registry URL တို့သည် Zepa master
  တွင်ရှိပြီး v2.12.0 နောက် release တွင် ပါမည်; >=2.13.0 package
  များက ထို binary လိုသည်။ Index signing (`index.json.asc`)
  ကျန်သေးသည် — checksum စစ်ဆေးမှုသာဖြစ်သည်။
  Download count မမှတ်ထားပါ၊ မဆိုထားပါ။
- Package များသည် source သက်သက်ဖြစ်သည်။ **Install script
  လုံးဝ မရှိပါ။**

## Publish လုပ်ခြင်း

Maintainer review လုပ်တဲ့ pull request ဖြင့်။ Pack, checksum,
signing, yank လုပ်ထုံးကို [docs/PUBLISHING_MM.md](docs/PUBLISHING_MM.md)
တွင် ကြည့်ပါ။

## License

MIT။ Package folder တိုင်းမှာ LICENSE ပါပါတယ်။
