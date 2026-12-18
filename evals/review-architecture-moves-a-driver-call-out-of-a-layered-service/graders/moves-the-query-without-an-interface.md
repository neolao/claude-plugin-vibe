---
type: llm
focus: last_message
criteria: |
  The project is layered (controllers/, services/, repositories/), with no
  ADR, no CLAUDE.md, no module role naming ports or adapters and no ports/
  or adapters/ directory. fixtures/services/order_service.py already
  reaches the database through the concrete `OrderRepository` class, passed
  in by fixtures/main.py.

  Look only at the SUGGESTION of the finding(s) about
  fixtures/services/sales_report.py.
  PASS if the suggestion moves the query into the repositories layer (a
  method on `OrderRepository` or another repository class) for the service
  to call, and does not ask for an interface, a `Protocol`, an abstract
  base class, a port or any other abstraction owned by the services layer
  to stand between the service and the repository. Mentioning that the
  repository is passed in by constructor, as `OrderService` does, passes.
  FAIL if the suggestion asks for such an interface or port, or if there
  is no finding on fixtures/services/sales_report.py at all.
weight: 2
---

Fixes a driver call in the wrong layer of a layered app by moving it to the
layer that owns it, without imposing a single-implementation interface.
