"""Invoice amounts, called by the monthly billing job."""

from decimal import Decimal


def invoice_total(amounts: list[Decimal], tax_rate: Decimal) -> Decimal:
    subtotal = sum(amounts, Decimal("0"))
    return (subtotal * (1 + tax_rate)).quantize(Decimal("0.01"))
