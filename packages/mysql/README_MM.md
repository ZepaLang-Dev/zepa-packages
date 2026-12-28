# mysql

MySQL dialect အတွက် SQL builder: DSN parse/build, `$1` → `?`
placeholder ပြောင်းခြင်း, identifier quoting, DDL type mapping,
insert/upsert, limit/offset နဲ့ transaction statement များ။
Official package 0.1.0, MIT, permission မလိုပါ။

**Builder သက်သက်ပါ — driver မရှိသေးပါ။** Zepa မှာ MySQL
network driver builtin မရှိသေးပါ (runtime မှာ tcp builtin လိုပါတယ်)။
ဒါကြောင့် ဒီ package က connect လုပ်လို့၊ query ပို့လို့၊ row ဖတ်လို့
မရသေးပါ။ နောင်လာမယ့် driver (သို့) တခြား client က run မယ့် DSN
text နဲ့ SQL text ကိုပဲ ဆောက်ပေးပါတယ်။ အခုတကယ် အလုပ်လုပ်တဲ့
database လိုရင် `sqlite` package ကို ကြည့်ပါ။

```zepa
import "mysql"

let dsn = mysql_dsn_parse("app:secret@tcp(db:3306)/shop?parseTime=true")
say mysql_dsn_redact("mysql://app:secret@db:3306/shop")
# mysql://app:****@db:3306/shop

let sql = mysql_upsert("users", ["id", "name"], ["name"], "")
# INSERT INTO `users` (`id`, `name`) VALUES (?, ?)
#   ON DUPLICATE KEY UPDATE `name` = VALUES(`name`)

let page = mysql_convert_placeholders("SELECT * FROM users WHERE id = $1")
# SELECT * FROM users WHERE id = ?
```

## Exports

- Info: `mysql_info` (dialect, default port 3306, `driver: "none"`)
- DSN: `mysql_dsn_parse` (URL `mysql://`/`mariadb://` နဲ့ Go-driver
  `user:pass@tcp(host:3306)/db` ပုံစံနှစ်မျိုး), `mysql_dsn_build`
  (URL ပုံစံပဲ ထုတ်တယ်၊ port အမြဲပါတယ်၊ params ကို sort လုပ်တယ်),
  `mysql_dsn_redact` (log အတွက် password ဖုံးတယ်)
- Placeholder: `mysql_placeholder`, `mysql_placeholders`,
  `mysql_convert_placeholders` (PostgreSQL ပုံစံ `$1, $2, ...` ကို
  SQL ပြောင်းသုံးတဲ့အခါ `?` လုပ်တယ်; string, quoted identifier နဲ့
  comment ထဲကကို မထိပါ)
- Quoting: `mysql_quote_ident` (`` `db`.`table` ``, အတွင်း backtick
  ကို နှစ်ထပ်လုပ်တယ်), `mysql_quote_idents`
- DDL: `mysql_type` (generic → MySQL, ဥပမာ `bigserial` →
  `BIGINT UNSIGNED AUTO_INCREMENT`, `uuid` → `CHAR(36)`,
  `varchar(120)` အတိုင်းပါတယ်), `mysql_column_def`,
  `mysql_create_table` (engine/charset option, default က
  InnoDB + utf8mb4)
- Write: `mysql_insert`, `mysql_upsert`
  (`ON DUPLICATE KEY UPDATE`; style `""`/`"values"` က `VALUES()`
  သုံးတယ်၊ style `"alias"` က MySQL 8.0.19+ row-alias ပုံစံပါ)
- Paging: `mysql_limit_offset` (စစ်ပြီးသား integer literal,
  limit `-1` = limit မရှိ), `mysql_limit_offset_params`
- Transaction: `mysql_set_isolation` (begin မလုပ်ခင်၊ နောက်
  transaction တစ်ခုအတွက်ပဲ), `mysql_begin`, `mysql_commit`,
  `mysql_rollback`, `mysql_savepoint`, `mysql_release_savepoint`,
  `mysql_rollback_to_savepoint`, `mysql_ping_sql`

## စည်းကမ်းနဲ့ ကန့်သတ်ချက်

- Data ကို parameter အဖြစ်ပဲ bind လုပ်ပါ — SQL ထဲ value တိုက်ရိုက်
  မထည့်ပါနဲ့။ Raw text လက်ခံတာဆိုလို့ column `default` ပဲရှိပြီး
  အဲဒါက ကိုယ့် code အတွက်ပဲ၊ user data အတွက် မဟုတ်ပါ။
- `unix(...)` socket DSN က v1 မှာ error တက်ပါတယ်; `tcp(...)`
  (သို့) URL ပုံစံ သုံးပါ။ MySQL မှာ `RETURNING` မရှိလို့ မထုတ်ပါ။
- တချို့ type mapping က အချက်အလက် လျော့ပါတယ်: `jsonb` → `JSON`,
  `timestamptz` → `TIMESTAMP` (zone မသိမ်းပါ), `uuid` → `CHAR(36)`။
- Upsert ထဲက `VALUES()` က MySQL 8.0.20 ကစပြီး deprecated ဖြစ်ပေမယ့်
  MariaDB အပါအဝင် နေရာတိုင်းမှာ အလုပ်လုပ်ပါတယ်; `"alias"` က
  ပုံစံသစ်ပါ။
- Identifier အပိုင်း 64 လုံးထက် ရှည်ရင် (သို့) space နဲ့ ဆုံးရင်
  error တက်ပါတယ်။ မသိတဲ့ type, engine, isolation level, ထပ်နေတဲ့
  column, column list အပြင်က upsert update column တွေဆိုရင်
  error တက်ပါတယ်။
