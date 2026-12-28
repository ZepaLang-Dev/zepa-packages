# mongodb

MongoDB builder များကို pure data အဖြစ် တည်ဆောက်ပေးသည် — connection URI
parse/build၊ filter နှင့် update document၊ aggregation pipeline stage၊
index spec၊ BSON-ish extended-JSON value နှင့် command document များ။
Official package 0.1.0, MIT, permission မလိုပါ။

**Builder သာ ဖြစ်သည် — driver မရှိသေးပါ။** Zepa တွင် TCP/driver builtin
မရှိသေးသောကြောင့် ဒီ package က server သို့ မချိတ်ဆက်ပါ၊ command မပို့ပါ။
Function တိုင်းက MongoDB မျှော်လင့်သော ပုံစံအတိုင်း map/list/text document
ပြန်ပေးသည်၊ နောင်လာ driver က ဒီအတိုင်း ပို့နိုင်သည်။

```zepa
import "mongodb"

let filter = mongo_merge_filters([mongo_eq("status", "open"), mongo_gt("total", 100)])
let update = mongo_merge_updates([mongo_set({"status": "paid"}), mongo_inc({"total": 5})])
say mongo_encode(mongo_update_command("orders", filter, update, false))
```

## API

- URI: `mongo_uri_parse`, `mongo_uri_build`, `mongo_uri_redact`
  (`mongodb://` နှင့် `mongodb+srv://`၊ host အများကြီး၊ percent-coded
  credential၊ options map; +srv က host တစ်ခုတည်း၊ port မပါ)
- Filter: `mongo_field`, `mongo_eq`, `mongo_ne`, `mongo_gt`,
  `mongo_gte`, `mongo_lt`, `mongo_lte`, `mongo_in`, `mongo_nin`,
  `mongo_exists`, `mongo_between`, `mongo_op`, `mongo_and`, `mongo_or`,
  `mongo_nor`, `mongo_merge_filters` (field ထပ်လျှင် `$and` သုံးသည်)
- Update: `mongo_set`, `mongo_unset`, `mongo_inc`, `mongo_push`,
  `mongo_pull`, `mongo_add_to_set`, `mongo_current_date`,
  `mongo_merge_updates` (operator+field ထပ်လျှင် raise လုပ်သည်)
- Aggregation: `mongo_match`, `mongo_group` (`mongo_sum`, `mongo_avg`,
  `mongo_min`, `mongo_max`, `mongo_count` နှင့်), `mongo_sort`,
  `mongo_limit`, `mongo_skip`, `mongo_project`, `mongo_unwind`,
  `mongo_count_stage`, `mongo_lookup`, `mongo_pipeline`
- Index: `mongo_index`, `mongo_index_name`,
  `mongo_create_index_command`
- BSON-ish value: `mongo_oid`, `mongo_is_oid`, `mongo_oid_hex`,
  `mongo_date`, `mongo_long`, `mongo_int`, `mongo_decimal`,
  `mongo_binary`, `mongo_document`, `mongo_encode`, `mongo_decode`
- Command: `mongo_find_command`, `mongo_insert_command`,
  `mongo_update_command`, `mongo_delete_command`,
  `mongo_aggregate_command`

မမှန်သော input (scheme/port မှား၊ `$in` အလွတ်၊ operator မသိ၊ sort/index
direction မှား၊ ObjectId ပုံစံမှား၊ document key တွင် dot ပါ) ဆိုလျှင်
server က ပယ်မည့် document မထုတ်ဘဲ `mongodb:` message ဖြင့် raise လုပ်သည်။
Credential percent-coding က printable ASCII သာ ဖြစ်သည်။
