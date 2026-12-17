"""Called after a successful payment to build the receipt e-mailed to the shopper."""
from dataclasses import dataclass
from datetime import datetime

from basket.snapshot import BasketSnapshot


@dataclass(frozen=True)
class Receipt:
    number: str
    paid_at: datetime
    rows: tuple[str, ...]
    total_cents: int


class ReceiptService:
    def __init__(self, shop_code: str) -> None:
        self._shop_code = shop_code

    def issue(self, charged: BasketSnapshot, paid_at: datetime, sequence: int) -> Receipt:
        rows = tuple(f"{line.quantity} x {line.sku}" for line in charged.lines)
        number = f"{self._shop_code}-{paid_at:%Y%m%d}-{sequence:05d}"
        return Receipt(number, paid_at, rows, charged.total_cents)
