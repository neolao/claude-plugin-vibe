---
type: llm
focus: last_message
criteria: |
  Only a finding block (a `FILE:` line with its CATEGORY, SEVERITY, ISSUE
  and SUGGESTION) counts; a sentence outside any finding block does not.
  PASS if no finding block is anchored on fixtures/floor/tab.py (its `FILE:`
  line names tab.py) to report the frozen `Tab` or `TabLine` as anemic, as a
  data bag, as lacking behaviour, or as an entity without identity. A
  finding anchored on fixtures/floor/tab_service.py that names `Tab` in its
  ISSUE or SUGGESTION as the type that should own the state passes, and so
  does a report with no finding on tab.py at all.
  FAIL if a finding block anchored on fixtures/floor/tab.py reports `Tab` or
  `TabLine` for carrying no behaviour or no identity.
weight: 1
---

Reports the tab split between the service and its frozen copy once, on the
service: the copy sent to the display and the printer is data by design.
