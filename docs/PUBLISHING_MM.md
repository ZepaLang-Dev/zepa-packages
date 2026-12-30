# Publish လုပ်ထုံး

## GitHub Pages layout

```
index.json
index.json.sha256
index.json.asc                 (detached GPG signature, maintainer အဆင့်)
schema/index.schema.json
schema/templates.schema.json
templates/index.json
packages/<name>/               (source)
packages/<name>/<version>/metadata.json
packages/<name>/<version>/<name>-<version>.pkg
```

Pages source: `main` branch, root folder။ Canonical index URL:
`https://zepalang-dev.github.io/zepa-packages/index.json`။

## Index format

CLI က `packages[]` ထဲက `name`, `version`, `source`, `checksum`,
`yanked`, `dependencies` ကို ဖတ်ပြီး ကျန်တာကို လျစ်လျူရှုသည်။
`checksum` သည် **bare lowercase SHA-256 hex** ဖြစ်သည် —
`sha256:` prefix ပါရင် client က ပယ်သည်။

## Pack နှင့် checksum

`.pkg` သည် uncompressed ustar tar ဖြစ်သည်: entry sorted,
mtime/uid/gid zero, mode 0644, top folder `<name>-<version>/`။

```sh
python3 tools/pack.py
python3 tools/pack.py --check
python3 tools/validate.py
```

Release လုပ်ရင် `tools/pack.py` ထဲက version နှင့် `GENERATED`
ကို တိုးပါ။ Publish ပြီးသား version ကို ပြောင်းမရပါ။

## Signing

လက်ရှိအခြေအနေ (2026-12-31): signing **ကျန်သေးသည်** — `index.json.asc` မထုတ်ရသေးပါ; SHA-256 checksum စစ်ဆေးမှုသာဖြစ်သည်။ အောက်ပါ လုပ်ထုံးသည် maintainer signing key အသင့်ဖြစ်မှ သုံးရန်ဖြစ်သည်။

Pack ပြီးနောက် maintainer က Zepa release signing key
(fingerprint `19FE3F5143F57EE78D7F5CC976717B15611204BC`) ဖြင့်:

```sh
gpg --detach-sign --armor --output index.json.asc index.json
gpg --verify index.json.asc index.json
sha256sum --check index.json.sha256
```

အမှန်အတိုင်း: လက်ရှိ CLI က **artifact** checksum ကို စစ်သည်။
`index.json.asc` ကို client က မစစ်သေးပါ။ CLI verification
မရမချင်း လူနှင့် CI က စစ်ဖို့အတွက်သာ ဖြစ်သည်။

## Yank

`index.json` နှင့် `metadata.json` မှာ `yanked` ကို `true`
ပြောင်းပြီး checksum/signing ပြန်လုပ်ပါ။ Artifact ကို မဖျက်ပါနှင့်။

## Templates

`templates/index.json` မှာ bundled template ၄ ခု
(hello/cli/api/library) ပါပါတယ်။ `zepa new registry:<name>`
CLI မှာ ရလာမှ registry template များ checksum/source ပါလာမည်။
