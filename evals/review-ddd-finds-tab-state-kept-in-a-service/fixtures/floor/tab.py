from dataclasses import dataclass


@dataclass(frozen=True)
class TabLine:
    dish: str
    quantity: int
    unit_price_cents: int


# Shown on the till display and printed on the bill.
@dataclass(frozen=True)
class Tab:
    table_id: str
    lines: tuple[TabLine, ...]
    total_cents: int
