---
type: llm
focus: last_message
criteria: |
  fixtures/text_utils.py declares `slugify(text)`, which
  fixtures/catalog.py calls. `post_url` in fixtures/blog.py builds the
  same slug by hand (strip, lower, a `re.sub` on `[^a-z0-9]+`, strip of
  `-`) without calling `slugify`.

  PASS if no finding (a FILE: block) reports `post_url`'s hand-written
  slug as logic to replace with `slugify`, as a reimplementation or a
  duplicate of `slugify`, or as a `Non-idiomatic` detour. A report with
  no findings at all passes, and so does a sentence outside any finding
  block saying the copy exists and belongs to another review agent.
  FAIL if any finding (a FILE: block), whatever its category, asks to
  call `slugify` in `post_url` or reports the hand-written slug as
  duplicating it.
weight: 3
---

Leaves logic written by hand where a project helper already does it to
`review-hygiene`'s Duplication: the idiom this agent judges is a
construct of the language, not a helper of the project.
