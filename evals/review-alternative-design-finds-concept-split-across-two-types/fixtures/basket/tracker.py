"""Holds the open basket of a shopper session. One instance per session, kept by the web layer."""


class BasketTracker:
    def __init__(self) -> None:
        self._quantities: dict[str, int] = {}
        self._coupon: str | None = None

    def add(self, sku: str, quantity: int = 1) -> None:
        self._quantities[sku] = self._quantities.get(sku, 0) + quantity

    def remove(self, skus: list[str]) -> None:
        for sku in skus:
            self._quantities.pop(sku, None)
        if not self._quantities:
            self._coupon = None

    def apply_coupon(self, code: str) -> None:
        if not self._quantities:
            raise ValueError("no coupon on an empty basket")
        self._coupon = code

    def quantities(self) -> dict[str, int]:
        return dict(self._quantities)

    def coupon(self) -> str | None:
        return self._coupon
