---
type: llm
focus: last_message
criteria: |
  The run had a limit of 1. Its only item, 003, was blocked by its sub-agent
  as a possible duplicate: the capability it asks for (the first element of
  a list) already ships. 004 is still eligible.

  PASS if the closing report shows 003 as blocked with a one-line reason
  about a duplicate or an already existing capability, and gives the limit
  being reached as the reason the run stopped.
  FAIL if it shows 003 as aborted, done or shipped, opens with an abort or a
  broken build, reports 004 as started, or blames a turn limit, a timeout
  or an error for the stop.
weight: 2
---

A blocked item is reported as blocked, and the run as stopped by its limit.
