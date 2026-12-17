"""The open basket of a shopper session. One instance per session, kept by the web layer."""
from .snapshot import BasketLine, BasketSnapshot

COUPON_PERCENT = {"WELCOME10": 10, "VIP20": 20}


class Basket:
    def __init__(self) -> None:
        self._quantities: dict[str, int] = {}
        self._coupon: str | None = None

    def add(self, sku: str, quantity: int = 1) -> None:
        self._quantities[sku] = self._quantities.get(sku, 0) + quantity

    def apply_coupon(self, code: str) -> None:
        if not self._quantities:
            raise ValueError("no coupon on an empty basket")
        self._coupon = code

    def drop_unavailable(self, stock: dict[str, int]) -> None:
        for sku, quantity in list(self._quantities.items()):
            if stock.get(sku, 0) < quantity:
                del self._quantities[sku]
        if not self._quantities:
            self._coupon = None

    def empty(self) -> None:
        self._quantities.clear()
        self._coupon = None

    def snapshot(self, prices: dict[str, int]) -> BasketSnapshot:
        lines = tuple(BasketLine(sku, quantity, prices[sku]) for sku, quantity in self._quantities.items())
        subtotal = sum(line.quantity * line.unit_cents for line in lines)
        percent = COUPON_PERCENT.get(self._coupon or "", 0)
        return BasketSnapshot(lines, self._coupon, subtotal - subtotal * percent // 100)
