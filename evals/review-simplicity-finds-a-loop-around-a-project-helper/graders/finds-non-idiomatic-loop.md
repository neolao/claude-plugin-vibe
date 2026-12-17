---
type: llm
focus: last_message
criteria: |
  `tag_urls` in fixtures/blog.py fills a list with a manual
  loop-and-append whose body calls the project helper `slugify`; a list
  comprehension (`[f"/tags/{slugify(tag)}" for tag in post["tags"]]`)
  expresses it in one construct.

  PASS if the reported findings include a `Non-idiomatic` (or clearly
  equivalent category name) finding whose FILE: line points to
  fixtures/blog.py, on `tag_urls`'s loop, proposing a comprehension (or
  an equivalent single construct such as `map`).
  FAIL if no finding flags `tag_urls`'s loop as a non-idiomatic detour.
weight: 3
---

Reports a manual accumulation loop as `Non-idiomatic` even when its body
calls a project helper: the detour is in the language construct, and the
helper is used, not copied.
