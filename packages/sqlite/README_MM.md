# sqlite

Guest `db_*` builtins ပေါ်က SQLite helpers။ v2.12.0 နောက် release လိုတယ်။
Permission: filesystem write။

Data ကို `?` param နဲ့ပဲ bind လုပ်ပါ — SQL ထဲ value တိုက်ရိုက် မထည့်ပါနဲ့။
Exports: `sqlite_open/memory/exec/query/query_one/count/begin/commit/rollback/close`။
