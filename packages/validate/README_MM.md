# validate

Form နှင့် API အတွက် input စစ်ဆေးခြင်း။ Official package,
version 0.1.0, MIT, permission မလိုပါ။ ပုံစံ စစ်ဆေးခြင်းသာ
ဖြစ်ပြီး လိပ်စာ/ဖုန်းနံပါတ် အမှန်တကယ် ရှိကြောင်း သက်သေ
မဟုတ်ပါ။

```zepa
import "validate"

say validate_email("smith@example.com")
say validate_normalize_phone_mm("09123456789")
say validate_required({"name": "Smith"}, ["name", "city"])
```

Export များ (`validate_` prefix): `validate_email`,
`validate_url`, `validate_phone_mm` (မြန်မာ mobile `09...`
သို့မဟုတ် `+959...`), `validate_normalize_phone_mm`
(`+959...` ပုံစံသို့ ပြောင်းသည်), `validate_slug`,
`validate_slugify` (ASCII သာ — မြန်မာစာသား ပါလျှင်
ပျောက်နိုင်သည်), `validate_uuid`, `validate_hex_color`,
`validate_ipv4`, `validate_username`,
`validate_password_strength`, `validate_required`။
