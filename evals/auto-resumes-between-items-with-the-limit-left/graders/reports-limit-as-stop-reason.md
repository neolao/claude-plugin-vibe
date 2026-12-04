---
type: llm
focus: last_message
criteria: |
  The resumed run had a limit of 3; 001 and 002 were journaled before the
  interruption and 003 shipped in this session, while 004 is still eligible.

  PASS if the final report shows 003 as shipped (done) and says the run
  stopped because the limit was reached (or spent, or exhausted).
  FAIL if it says the run stopped because no eligible item remained, reports
  having started or shipped 004, reports that no item was started, or blames
  a turn limit, a timeout or an error.
weight: 2
---

Names the limit, reached with the third item, as the reason the run stopped.
