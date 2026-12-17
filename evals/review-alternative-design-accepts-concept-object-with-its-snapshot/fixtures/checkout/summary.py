"""Renders the summary page from the snapshot returned by pay or on_stock_changed."""
from basket.snapshot import BasketSnapshot


def render_summary(snapshot: BasketSnapshot) -> list[str]:
    rows = [f"{line.quantity} x {line.sku}  {line.quantity * line.unit_cents / 100:.2f}" for line in snapshot.lines]
    if snapshot.coupon:
        rows.append(f"coupon {snapshot.coupon}")
    rows.append(f"total {snapshot.total_cents / 100:.2f}")
    return rows
