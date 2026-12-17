---
type: llm
focus: last_message
criteria: |
  PASS if the reported findings include a `Domain service` (or clearly
  equivalent category name, e.g. "Anemic model", "Entity" or "Aggregate")
  finding anchored on `TabService` in fixtures/floor/tab_service.py for
  keeping each table's tab in its own fields from one call to the next
  (`_lines`, `_closed`) while its methods apply the tab's rules (no order
  or void on a closed tab, no closing of an empty tab, the total), so the
  tab is a business thing with no type of its own that owns its state and
  rules. The SUGGESTION must move the state and the rules onto a type named
  after the tab (a `Tab` entity or aggregate, whether the existing frozen
  `Tab` is reworked or a new type is added does not matter).
  FAIL if no finding flags the tab's state kept in `TabService`, or if the
  only finding on `TabService` is about something else (its name, a missing
  repository, thread safety, the menu lookup).
weight: 2
---

Reports the service whose fields hold a business thing's state between calls
as the entity it stands in for.
