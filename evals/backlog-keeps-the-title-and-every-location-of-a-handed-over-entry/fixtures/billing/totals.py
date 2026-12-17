"""Invoice totals. Called once per invoice, after its lines are built."""

from billing.lines import Line, line_amounts


def subtotal(lines: list[Line]) -> float:
    amount = 0.0
    for line in lines:
        amount += line.quantity * line.unit_price
    return amount


def discount_amount(amount: float, percent: int) -> float:
    if percent <= 0:
        return 0.0
    if percent >= 100:
        return amount
    return amount * percent / 100


def shipping_fee(amount: float, free_from: float, fee: float) -> float:
    if amount >= free_from:
        return 0.0
    return fee


def invoice_total(lines: list[Line], tax_rate: float, fee: float) -> float:
    amount = 0.0
    for value in line_amounts(lines, tax_rate):
        amount += value
    return round(amount + fee, 2)
