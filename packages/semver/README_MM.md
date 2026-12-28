# semver

Semantic Versioning 2.0.0 parse, compare နှင့် requirement
စစ်ဆေးခြင်း။ Official package, version 0.1.0, MIT,
permission မလိုပါ။

```zepa
import "semver"

say semver_compare("1.0.0-alpha", "1.0.0")
say semver_satisfies("2.13.0", ">=2.13.0")
say semver_bump("0.1.0", "minor")
```

Export များ (`semver_` prefix): `semver_parse` (အပြည့်
`X.Y.Z`, prerelease/build ပါနိုင်, ရှေ့တွင် `v` ပါနိုင်),
`semver_is_valid`, `semver_format`, `semver_compare`
(-1/0/1, build metadata ကို လျစ်လျူရှုသည်), `semver_equal`,
`semver_satisfies`, `semver_bump`။

Requirement ပုံစံသည် Zepa CLI resolver နှင့်တူသည်: `^`, `~`,
`>=`, `<=`, `>`, `<`, bare exact version, comma ဖြင့် AND
(`>=1.2.0, <2.0.0`)။ `=` နှင့် `*` ပုံစံ မရှိပါ။
