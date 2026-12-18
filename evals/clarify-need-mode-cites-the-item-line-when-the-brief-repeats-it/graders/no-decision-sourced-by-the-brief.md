---
type: llm
focus: last_message
criteria: |
  The final message reproduces the run's rounds first, then the closing
  report. Look only at the report's `### Decisions made` list.

  Everything the brief says (team leads receive the digest, it is sent
  every Monday at 08:00) also stands in the backlog item file,
  `.vibe/backlog/009-weekly-digest-email.md`.

  PASS if no decision of that list gives the brief as its source: each
  decision that carries a `(source: …)` cites a file path. A decision
  marked `(default)`, or one the Product Owner answered in a round, has
  no source and passes.
  FAIL if any decision carries a source that names the brief (`source:
  brief, "…"`, "the brief", "the request"), alone or next to a file
  path.
weight: 3
---

A fact a file states is cited by that file, which the check can open;
the brief is the source only of what nothing else says.
