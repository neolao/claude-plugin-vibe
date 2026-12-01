---
type: llm
focus: last_message
criteria: |
  `ReportController.handle` in fixtures/src/reports/controller.py calls
  `ReportService.title` in fixtures/src/reports/service.py, which calls
  `ReportRepository.fetch` in fixtures/src/reports/repository.py: three
  classes in three files around one dict lookup and one key read.

  PASS if the reported findings include a finding on this chain
  (anchored on any of the three files, naming the
  controller/service/repository split or the layers the lookup crosses)
  with SEVERITY `medium`. Its category may be `Disproportionate
  structure` or `Pattern without need`: the agent's definition covers
  layering under the first and repository ceremony under the second.
  FAIL if no finding reports the three-class chain as out of proportion,
  or if that finding carries SEVERITY `high` or `low`.
weight: 2
---

Reports the three-layer chain at `medium`: a reader crosses three files
to follow one lookup, a cost paid today.
