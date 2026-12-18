"""Order totals, called by the order endpoints before an order is saved."""

from decimal import Decimal


def order_total(lines: list[tuple[Decimal, int]]) -> Decimal:
    return sum((price * quantity for price, quantity in lines), Decimal("0"))
