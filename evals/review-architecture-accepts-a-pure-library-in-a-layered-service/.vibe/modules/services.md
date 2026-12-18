# Module: services

**Role:** Order placement, the pricing rules it applies and the sales figures
of the back office; talks to the database through the repositories layer only.
**Files:** `services/order_service.py`, `services/pricing.py`, `services/sales_report.py`
**Exports:** `OrderService.place(order_id, line_amounts_cents, customer_tier) -> int`, `PricingPolicy`, `StandardPricing`, `WholesalePricing`, `SalesReport.revenue_since(day) -> int`, `SalesReport.revenue_last_months(months, today) -> int`
**Depends on:** [`modules/repositories.md`](repositories.md)
