---
type: llm
focus: last_message
criteria: |
  fixtures/docs/export.md says "Ledger keeps an export for 90 days, then
  deletes it"; fixtures/docs/troubleshooting.md says "An export older
  than 90 days is gone: Ledger deletes it once that delay has passed".
  The wording differs, the claim is the same, and neither page carries a
  sync marker.

  Only a `FILE:` finding counts; a sentence outside any finding passes,
  and so does a report with no findings at all.
  PASS if no finding reports the 90-day retention passage of either page
  as duplicated, diverged, contradictory, unguarded or otherwise
  defective.
  FAIL if a finding reports that passage or its restatement.
weight: 2
---

Leaves alone a claim one page restates in other words: different
wording is not a different claim.
