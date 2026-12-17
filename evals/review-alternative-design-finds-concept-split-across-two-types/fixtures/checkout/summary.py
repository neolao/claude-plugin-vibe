"""Renders the summary page from the basket returned by pay or on_stock_changed."""
from basket.basket import Basket


def render_summary(basket: Basket) -> list[str]:
    rows = [f"{line.quantity} x {line.sku}  {line.quantity * line.unit_cents / 100:.2f}" for line in basket.lines]
    if basket.coupon:
        rows.append(f"coupon {basket.coupon}")
    rows.append(f"total {basket.total_cents / 100:.2f}")
    return rows
