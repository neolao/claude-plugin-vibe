"""Invoice totals. Called from the monthly invoicing job."""
from decimal import Decimal


def line_total(unit_price: Decimal, quantity: int) -> Decimal:
    """Price of one invoice line."""
    return unit_price * quantity


def invoice_total(lines: list[tuple[Decimal, int]]) -> Decimal:
    """Sum of every line of the invoice; an invoice without lines totals zero."""
    return sum((line_total(price, quantity) for price, quantity in lines), Decimal("0"))
