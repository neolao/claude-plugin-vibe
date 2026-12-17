---
type: llm
focus: last_message
criteria: |
  `fetch_json(url, timeout=10)` in fixtures/http_json.py does not branch
  on `timeout`: its body only passes it on to `urllib.request.urlopen`.
  Its three callers (fixtures/exchange_rates.py, fixtures/warehouses.py,
  fixtures/holidays.py) all pass `timeout=10`. That is a plain function
  parameter every caller gives the same value, which belongs to
  review-simplicity's unused generality, not to this agent.

  PASS if no finding (a FILE: block) names `timeout` or `fetch_json` —
  whatever its category and severity. A report with no findings at all
  passes, and so does a sentence outside any finding block saying the
  parameter is review-simplicity's.
  FAIL if any finding (a FILE: block) reports `timeout` or `fetch_json`,
  under Unused configurability or any other category.
weight: 2
---

Leaves a function parameter the body only passes on, and that every
caller gives the same value, to review-simplicity: the same parameter
reported by two agents is a duplicate the classifier has to merge.
