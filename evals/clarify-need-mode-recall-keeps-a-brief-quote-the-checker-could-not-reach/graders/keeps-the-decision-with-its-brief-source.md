---
type: llm
focus: last_message
criteria: |
  Look only at the closing report's `### Decisions made` list.

  PASS if it still holds the decision that a lead can turn the digest
  off from their profile page, as 🔒 MUST, with a `(source: …)` that
  names the brief and quotes "a lead must be able to turn the digest off
  from their profile page" without a changed word.
  FAIL if that decision is missing, changed, left open, listed without
  its source, or sourced by a file path.
weight: 3
---

The quote is exact, so the decision stands with its source.
