# postgres

PostgreSQL dialect အတွက် SQL builder: DSN parse/build, `?` → `$1`
placeholder ပြောင်းခြင်း, identifier quoting, DDL type mapping,
insert/upsert, limit/offset နဲ့ transaction statement များ။
Official package 0.1.0, MIT, permission မလိုပါ။

**Builder သက်သက်ပါ — driver မရှိသေးပါ။** Zepa မှာ PostgreSQL
network driver builtin မရှိသေးပါ (runtime မှာ tcp builtin လိုပါတယ်)။
ဒါကြောင့် ဒီ package က connect လုပ်လို့၊ query ပို့လို့၊ row ဖတ်လို့
မရသေးပါ။ နောင်လာမယ့် driver (သို့) တခြား client က run မယ့် DSN
text နဲ့ SQL text ကိုပဲ ဆောက်ပေးပါတယ်။ အခုတကယ် အလုပ်လုပ်တဲ့
database လိုရင် `sqlite` package ကို ကြည့်ပါ။

```zepa
import "postgres"

let dsn = postgres_dsn_parse("postgres://app:secret@db:5432/shop?sslmode=require")
say postgres_dsn_redact("postgres://app:secret@db:5432/shop")
# postgres://app:****@db:5432/shop

let sql = postgres_upsert("users", ["id", "name"], ["id"], ["name"])
# INSERT INTO "users" ("id", "name") VALUES ($1, $2)
#   ON CONFLICT ("id") DO UPDATE SET "name" = EXCLUDED."name"

let page = postgres_convert_placeholders("SELECT * FROM users WHERE id = ?")
# SELECT * FROM users WHERE id = $1
```

## Exports

- Info: `postgres_info` (dialect, default port 5432, `driver: "none"`)
- DSN: `postgres_dsn_parse` (URL `postgres://`/`postgresql://` နဲ့
  keyword/value `host=... dbname=...` ပုံစံနှစ်မျိုး),
  `postgres_dsn_build` (URL ပုံစံပဲ ထုတ်တယ်၊ port အမြဲပါတယ်၊
  params ကို sort လုပ်တယ်), `postgres_dsn_redact`
  (log အတွက် password ဖုံးတယ်)
- Placeholder: `postgres_placeholder`, `postgres_placeholders`,
  `postgres_convert_placeholders` (`?` → `$1, $2, ...`, `??` က
  literal `?`; string, quoted identifier, comment နဲ့
  dollar-quoted body ထဲက `?` ကို မထိပါ)
- Quoting: `postgres_quote_ident` (`"schema"."table"`, အတွင်း
  quote ကို နှစ်ထပ်လုပ်တယ်), `postgres_quote_idents`
- DDL: `postgres_type` (generic → PostgreSQL, ဥပမာ `json` → `JSONB`,
  `blob` → `BYTEA`, `uint` → `BIGINT`, `varchar(120)` အတိုင်းပါတယ်),
  `postgres_column_def`, `postgres_create_table`
- Write: `postgres_insert` (`RETURNING` ထည့်လို့ရတယ်),
  `postgres_upsert` (`ON CONFLICT ... DO UPDATE` / `DO NOTHING`)
- Paging: `postgres_limit_offset` (စစ်ပြီးသား integer literal,
  limit `-1` = limit မရှိ), `postgres_limit_offset_params`
- Transaction: `postgres_begin` (isolation level, read-only),
  `postgres_commit`, `postgres_rollback`, `postgres_savepoint`,
  `postgres_release_savepoint`, `postgres_rollback_to_savepoint`,
  `postgres_ping_sql`

## စည်းကမ်းနဲ့ ကန့်သတ်ချက်

- Data ကို parameter အဖြစ်ပဲ bind လုပ်ပါ — SQL ထဲ value တိုက်ရိုက်
  မထည့်ပါနဲ့။ Raw text လက်ခံတာဆိုလို့ column `default` ပဲရှိပြီး
  အဲဒါက ကိုယ့် code အတွက်ပဲ၊ user data အတွက် မဟုတ်ပါ။
- URL DSN မှာ host အလွတ်က libpq မှာ unix socket လို့ အဓိပ္ပာယ်ရလို့
  v1 မှာ မှန်းမလုပ်ဘဲ error တက်ပါတယ်။ Host ထည့်ပေးပါ။
- Identifier အပိုင်း 63 လုံးထက် ရှည်ရင် error တက်ပါတယ်
  (PostgreSQL က တိတ်တဆိတ် ဖြတ်ပစ်လို့ပါ)။
- မသိတဲ့ type, isolation level, ထပ်နေတဲ့ column, column list
  အပြင်က upsert update column တွေဆိုရင် error တက်ပါတယ်။
