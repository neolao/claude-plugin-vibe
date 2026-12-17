"""The basket as shown on the summary page and charged by the payment provider."""
from dataclasses import dataclass


@dataclass(frozen=True)
class BasketLine:
    sku: str
    quantity: int
    unit_cents: int


@dataclass(frozen=True)
class BasketSnapshot:
    lines: tuple[BasketLine, ...]
    coupon: str | None
    total_cents: int
