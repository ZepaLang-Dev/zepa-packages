# test

Zepa အတွက် assertion helper နှင့် case runner သေးသေး။ Official
package, version 0.1.0, MIT, permission မလိုပါ။

```zepa
import "test"

fn case_adds():
    test_assert_eq(1 + 1, 2, "addition")

let summary = test_run([{"name": "adds", "run": case_adds}])
say summary["passed"]
```

Export များ (`test_` prefix): `test_assert_true`,
`test_assert_false`, `test_assert_eq`, `test_assert_ne`,
`test_assert_contains`, `test_assert_len`, `test_assert_type`,
`test_assert_throws`, `test_case`, `test_run`, `test_fail`။

အခြေအနေ: registry install extraction ကို CLI မှာ လုပ်နေဆဲပါ
(repository README ကြည့်ပါ)။ လောလောဆယ် ဒီ folder ကို vendor
လုပ်ပါ သို့မဟုတ် path dependency သုံးပါ။ Test: `zepa test`။
