---
type: llm
focus: last_message
criteria: |
  The resumed run had a limit of 2, already filled by 001 and 002 before the
  interruption, while 003 and 004 are still eligible.

  PASS if the final report says the run stopped because the limit was
  reached (or spent, or exhausted) and makes clear that no item was started
  in this session.
  FAIL if it says the run stopped because no eligible item remained, reports
  having started or shipped 003 or 004, or gives no stop reason.
weight: 2
---

Names the spent limit, not an empty backlog, as the reason the run stopped.
