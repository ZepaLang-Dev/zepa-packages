# mongodb

MongoDB builders as pure data: connection URI parse/build, filter and
update documents, aggregation pipeline stages, index specs, BSON-ish
extended-JSON values, and command documents. Official package, version
0.1.0, MIT, no permissions.

**Builder only — no driver yet.** Zepa has no TCP/driver builtin today,
so nothing here connects to a server or sends a command. Every function
returns a plain map/list/text document in the shape MongoDB expects, so
a future driver can send them unchanged.

```zepa
import "mongodb"

let parts = mongo_uri_parse("mongodb+srv://bob:pw@cluster0.example.net/app?retryWrites=true")
let filter = mongo_merge_filters([mongo_eq("status", "open"), mongo_gt("total", 100)])
let update = mongo_merge_updates([mongo_set({"status": "paid"}), mongo_inc({"total": 5})])
let pipeline = mongo_pipeline([
    mongo_match(mongo_eq("status", "paid")),
    mongo_group("$city", {"orders": mongo_count(), "revenue": mongo_sum("$total")}),
    mongo_sort({"revenue": -1}),
    mongo_limit(10)
])
say mongo_encode(mongo_aggregate_command("orders", pipeline))
```

## API

- URI: `mongo_uri_parse`, `mongo_uri_build`, `mongo_uri_redact`
  (`mongodb://` and `mongodb+srv://`, multiple hosts, percent-coded
  credentials, options map; +srv takes one host and no port)
- Filters: `mongo_field`, `mongo_eq`, `mongo_ne`, `mongo_gt`,
  `mongo_gte`, `mongo_lt`, `mongo_lte`, `mongo_in`, `mongo_nin`,
  `mongo_exists`, `mongo_between`, `mongo_op`, `mongo_and`, `mongo_or`,
  `mongo_nor`, `mongo_merge_filters` (repeated field falls back to `$and`)
- Updates: `mongo_set`, `mongo_unset`, `mongo_inc`, `mongo_push`,
  `mongo_pull`, `mongo_add_to_set`, `mongo_current_date`,
  `mongo_merge_updates` (same operator+field twice raises)
- Aggregation: `mongo_match`, `mongo_group` with `mongo_sum`,
  `mongo_avg`, `mongo_min`, `mongo_max`, `mongo_count`, `mongo_sort`,
  `mongo_limit`, `mongo_skip`, `mongo_project`, `mongo_unwind`,
  `mongo_count_stage`, `mongo_lookup`, `mongo_pipeline`
- Indexes: `mongo_index`, `mongo_index_name`,
  `mongo_create_index_command` (directions `1`, `-1`, `"text"`,
  `"2dsphere"`, `"hashed"`; generated names use sorted key order)
- BSON-ish values: `mongo_oid`, `mongo_is_oid`, `mongo_oid_hex`,
  `mongo_date`, `mongo_long`, `mongo_int`, `mongo_decimal`,
  `mongo_binary`, `mongo_document`, `mongo_encode`, `mongo_decode`
- Commands: `mongo_find_command`, `mongo_insert_command`,
  `mongo_update_command`, `mongo_delete_command`,
  `mongo_aggregate_command`

Invalid input (bad scheme/port, empty `$in`, unknown operator, bad sort
or index direction, malformed ObjectId, dotted document key) raises with
a `mongodb:` message instead of producing a document the server rejects.
Credential percent-coding covers printable ASCII.
