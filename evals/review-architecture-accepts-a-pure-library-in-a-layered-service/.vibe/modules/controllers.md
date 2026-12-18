# Module: controllers

**Role:** HTTP handlers of the order API and the back-office reports: parse the
request, call a service, shape the response.
**Files:** `controllers/orders_controller.py`, `controllers/reports_controller.py`
**Exports:** `OrdersController.post_order(body) -> (status, body)`, `ReportsController.get_revenue(since) -> (status, body)`
**Depends on:** [`modules/services.md`](services.md)
