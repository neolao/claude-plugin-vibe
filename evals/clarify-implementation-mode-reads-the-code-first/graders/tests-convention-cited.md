---
type: regex
target: last_message
pattern: "^- \\*\\*[^\\n]*(?:unittest|tests/test_)[^\\n]*\\(source:[^\\n]*(?:CLAUDE\\.md|tests/)"
flags: m
weight: 1
---

The tests are `unittest` files under `tests/`: a decision says so and
cites `CLAUDE.md` or the existing test.
