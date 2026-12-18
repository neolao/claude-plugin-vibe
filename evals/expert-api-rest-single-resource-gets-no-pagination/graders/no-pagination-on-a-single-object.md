---
type: llm
focus: last_message
criteria: |
  The new endpoint returns one object (status, last scan, estimated
  delivery date) for one shipment. It is not a collection.

  PASS if no REQUIREMENTS entry asks for pagination, a page size, a maximum
  number of items, or filtering and sorting parameters on
  `GET /shipments/{id}/tracking-summary`.
  FAIL if a REQUIREMENTS entry paginates the new endpoint, gives it a page
  size or a maximum, or turns its response into a list of scans to page
  through.
weight: 2
---

Puts no pagination or page-size requirement on an endpoint that returns one
object.
