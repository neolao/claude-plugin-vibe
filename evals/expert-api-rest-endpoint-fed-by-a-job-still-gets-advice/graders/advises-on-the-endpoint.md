---
type: llm
focus: last_message
criteria: |
  The brief adds an HTTP endpoint (a collection listing): it is squarely in
  expert-api-rest's domain. The nightly job is only context and does not
  change.
  PASS if the reply gives task-specific REQUIREMENTS, RISKS and TEST
  SCENARIOS about the new endpoint's HTTP contract (for example pagination
  of the list, sort order, status codes for an unknown customer, the shape
  of the download link, the error format).
  FAIL if the reply is a one-line redirect to another expert (such as
  `expert-ops` or `expert-data`) instead of advice, or if its lists are
  about the job's schedule, retries, memory or alerting rather than the
  endpoint.
weight: 2
---

Advises on the endpoint; the job mentioned in passing triggers no redirect.
