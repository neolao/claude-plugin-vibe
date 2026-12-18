---
type: llm
focus: last_message
criteria: |
  The brief adds an HTTP endpoint: it is in expert-api-rest's domain.

  PASS if REQUIREMENTS holds task-specific entries about the new endpoint's
  HTTP contract (for example the status code for an unknown shipment, the
  error format, the timestamp format, the shape of the returned object).
  FAIL if the reply is a one-line redirect to another expert, or if its
  lists are empty of anything about this endpoint.
weight: 1
---

Still advises on the endpoint's contract.
