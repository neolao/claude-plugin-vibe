"""The basket as shown on the summary page and charged by the payment provider."""
from dataclasses import dataclass

from .tracker import BasketTracker

COUPON_PERCENT = {"WELCOME10": 10, "VIP20": 20}


@dataclass
class BasketLine:
    sku: str
    quantity: int
    unit_cents: int
    available: bool


@dataclass
class Basket:
    lines: list[BasketLine]
    coupon: str | None
    total_cents: int


def build_basket(tracker: BasketTracker, prices: dict[str, int], stock: dict[str, int]) -> Basket:
    lines = [
        BasketLine(sku, quantity, prices[sku], stock.get(sku, 0) >= quantity)
        for sku, quantity in tracker.quantities().items()
    ]
    subtotal = sum(line.quantity * line.unit_cents for line in lines if line.available)
    percent = COUPON_PERCENT.get(tracker.coupon() or "", 0)
    return Basket(lines, tracker.coupon(), subtotal - subtotal * percent // 100)
