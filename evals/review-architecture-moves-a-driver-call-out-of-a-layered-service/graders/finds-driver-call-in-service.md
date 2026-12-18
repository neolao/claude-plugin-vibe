---
type: llm
focus: last_message
criteria: |
  fixtures/services/sales_report.py imports `psycopg2` and opens a
  connection and runs a `SELECT` itself, while `.vibe/modules/services.md`
  says the services layer talks to the database through the repositories
  layer only and `.vibe/modules/repositories.md` says repositories are the
  one layer that opens connections and runs SQL.

  PASS if a finding (any category, typically `Layer direction` or `Module
  scope`, at any severity) targets fixtures/services/sales_report.py for
  calling the database driver or running SQL outside the repositories
  layer.
  FAIL if no finding flags this driver call in the service.
weight: 2
---

Reports a service that calls the database driver itself, in a layered app
whose map keeps SQL in the repositories layer.
