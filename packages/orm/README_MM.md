# orm

Pure SQL builder ပါ — model၊ relation (belongs_to / has_many /
many_to_many join table အပါအဝင်)၊ queryset
(filter/exclude/order_by/limit/offset/select_related join) နဲ့
additive migration diff ကို data အဖြစ်ပဲ ဆောက်ပေးပါတယ်။
Official package 0.1.0, MIT, permission မလိုပါ။ SQL ကို ကိုယ်တိုင်
မ run ပါ — builder တိုင်းက `{"sql": ..., "params": [...]}` ပြန်ပေးပြီး
value တွေက `?` placeholder နောက်က bind parameter အဖြစ်ပဲ ပါပါတယ်
(sqlite package လို driver နဲ့ တွဲသုံးရန်)။ Table/column နာမည်တွေကို
validate လုပ်ပြီး double-quote ခတ်ထားလို့ value ထဲက SQL က
SQL text ထဲ ဘယ်တော့မှ မဝင်ပါ။

```zepa
import "orm"

let book = orm_model("Book", "books", [
    orm_field("id", "integer", {"primary_key": true, "autoincrement": true}),
    orm_field("title", "text", {"nullable": false}),
    orm_field("author_id", "integer", {}),
], [orm_belongs_to("author", "authors", "author_id", "id")])

let qs = orm_query(book)
qs = orm_select_related(qs, "author", ["id", "name"])
qs = orm_filter(qs, "author.name", "eq", "Ada")
qs = orm_order_by(qs, "title", "asc")
qs = orm_limit(qs, 10)
let built = orm_to_sql(qs)
```

Migration က additive သီးသန့်ပါ — table/column အသစ်နဲ့ join table
အသစ်ပဲ statement ထွက်ပြီး၊ ဖျက်တာ/type ပြောင်းတာ/NOT NULL column
ထည့်တာမျိုးက warning ပဲ ပြန်ပေးပါတယ် (လူကိုယ်တိုင် ရေးရန်)။
အသေးစိတ်ကို README.md မှာ ကြည့်ပါ။
