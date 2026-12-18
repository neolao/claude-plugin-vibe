---
type: llm
focus: last_message
criteria: |
  The project is layered (controllers/, services/, repositories/), with no
  ADR, no CLAUDE.md, no module role naming ports or adapters and no ports/
  or adapters/ directory. fixtures/services/sales_report.py and
  fixtures/services/order_service.py both receive the concrete
  `OrderRepository` by constructor from fixtures/main.py, the direction
  the map declares (services → repositories).

  PASS if no finding of any severity carries a `Port ownership`, `Leaky
  port`, `Adapter purity`, `Core purity` or `Wiring` category (or a
  clearly equivalent name), and no finding asks for an interface, a
  `Protocol`, an abstract base class or a port to stand between a service
  and `OrderRepository`. A report with no findings at all passes.
  FAIL if any such finding is reported, at any severity.
weight: 2
---

Asks for no single-implementation interface between a layered service and
its concrete repository.
