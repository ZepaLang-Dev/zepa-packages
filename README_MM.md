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
| `json` | 0.1.0 | မရှိ | Safe decode, path lookup, merge, pretty print |
| `log` | 0.1.0 | မရှိ | Level ပါ structured logging |
| `test` | 0.1.0 | မရှိ | Assertion helper နှင့် case runner |

## အခြေအနေ အမှန်

- CLI က ဒီ index format ကို resolve လုပ်နိုင်ပြီး artifact SHA-256
  စစ်နိုင်ကာ yanked version ကို ကျော်ပြီး offline cache သုံးနိုင်သည်။
  Checksum များ အစစ်ဖြစ်ပြီး `python3 tools/pack.py --check` ဖြင့်
  ပြန်စစ်နိုင်သည်။
- `zepa add` တစ်ဆင့်တည်း install, `.pkg` extract လုပ်ပြီး import
  ရအောင်လုပ်ခြင်း၊ default registry URL တို့သည် CLI မှာ
  လုပ်နေဆဲဖြစ်သည်။ လောလောဆယ် vendor သို့မဟုတ် path dependency
  သုံးပါ။ Download count မမှတ်ထားပါ၊ မဆိုထားပါ။
- Package များသည် source သက်သက်ဖြစ်သည်။ **Install script
  လုံးဝ မရှိပါ။**

## Publish လုပ်ခြင်း

Maintainer review လုပ်တဲ့ pull request ဖြင့်။ Pack, checksum,
signing, yank လုပ်ထုံးကို [docs/PUBLISHING_MM.md](docs/PUBLISHING_MM.md)
တွင် ကြည့်ပါ။

## License

MIT။ Package folder တိုင်းမှာ LICENSE ပါပါတယ်။
