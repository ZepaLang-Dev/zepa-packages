# test

Assertion helpers and a small case runner for Zepa. Official
package, version 0.1.0, MIT, no permissions.

```zepa
import "test"

fn case_adds():
    test_assert_eq(1 + 1, 2, "addition")

let summary = test_run([{"name": "adds", "run": case_adds}])
say summary["passed"]
```

Exports (flat names, `test_` prefix): `test_assert_true`,
`test_assert_false`, `test_assert_eq`, `test_assert_ne`,
`test_assert_contains`, `test_assert_len`, `test_assert_type`,
`test_assert_throws`, `test_case`, `test_run`, `test_fail`.

Status: registry install extraction is still landing in the CLI
(see the repository README). Until then, vendor this folder or use
a path dependency. Run its own tests from this folder: `zepa test`.
