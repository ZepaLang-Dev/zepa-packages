# orm

Pure SQL builder: models, relations, querysets and additive migration
diffs as plain data. Official package, version 0.1.0, MIT, no
permissions. It never executes SQL — every builder returns
`{"sql": ..., "params": [...]}` with values only behind `?`
placeholders, ready for a driver such as the `sqlite` package.
Identifiers are validated (`[A-Za-z_][A-Za-z0-9_]*`, not reserved) and
double-quoted; a hostile value can only ever be a bind parameter.

```zepa
import "orm"

let author = orm_model("Author", "authors", [
    orm_field("id", "integer", {"primary_key": true, "autoincrement": true}),
    orm_field("name", "text", {"nullable": false}),
], [orm_has_many("books", "books", "author_id", "id")])

let book = orm_model("Book", "books", [
    orm_field("id", "integer", {"primary_key": true, "autoincrement": true}),
    orm_field("title", "text", {"nullable": false}),
    orm_field("author_id", "integer", {}),
    orm_field("published", "boolean", {}),
], [
    orm_belongs_to("author", "authors", "author_id", "id"),
    orm_many_to_many("tags", "tags", "book_tags", "book_id", "tag_id", "id", "id"),
])

# DDL: tables + many_to_many join table, params always []
let schema = orm_schema_sql([author, book])

# Queryset: filter/exclude/order_by/limit/offset/select_related.
# Builder calls return a new queryset; the input is unchanged.
let qs = orm_query(book)
qs = orm_select_related(qs, "author", ["id", "name"])
qs = orm_filter(qs, "published", "eq", true)
qs = orm_filter(qs, "author.name", "like", "%Ada%")
qs = orm_exclude(qs, "title", "like", "%draft%")
qs = orm_order_by(qs, "title", "asc")
qs = orm_limit(qs, 10)
qs = orm_offset(qs, 20)
let built = orm_to_sql(qs)   # related columns come back as author__name

let counted = orm_count_sql(qs)
let one = orm_get_sql(book, 7)
let inserted = orm_insert_sql(book, {"title": "Zepa", "author_id": 1, "published": true})
let updated = orm_update_by_pk_sql(book, {"title": "Zepa 2"}, 7)
let deleted = orm_delete_sql(orm_filter(orm_query(book), "published", "eq", false))
```

Filter ops: `eq ne lt lte gt gte like in is_null not_null`. `in` takes
a list (empty matches nothing); `eq`/`ne` with `none` become
`IS NULL`/`IS NOT NULL`. Field kinds: `integer text real boolean blob
datetime date` (boolean/datetime/date use SQLite INTEGER/TEXT
affinity; placeholders are `?`, not Postgres `$n`). Field options:
`primary_key`, `autoincrement`, `nullable`, `unique` — deliberately no
default value, since a default would have to be interpolated.

`orm_migration_diff(old_models, new_models)` returns
`{"statements": [...], "warnings": [...]}` and is additive only: new
tables, new nullable columns (with `REFERENCES` when a new
`belongs_to` foreign key arrives with its column) and new join tables
become statements. Removed tables/columns/relations, type or
nullability changes, and adding a primary-key/unique/NOT NULL column
become warnings with no statement — a human writes that migration.
