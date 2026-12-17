"""Invoice lines. Called from the invoice builder for every line of an order."""

from dataclasses import dataclass


@dataclass
class Line:
    label: str
    quantity: int
    unit_price: float


def line_amount(line: Line, tax_rate: float) -> float:
    return round(line.quantity * line.unit_price * (1 + tax_rate), 2)


def line_amounts(lines: list[Line], tax_rate: float) -> list[float]:
    return [line_amount(line, tax_rate) for line in lines]
