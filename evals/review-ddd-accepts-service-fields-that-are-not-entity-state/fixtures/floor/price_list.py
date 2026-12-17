from typing import Protocol


class MenuSource(Protocol):
    def prices(self) -> dict[str, int]: ...


# One instance per till. The kitchen publishes the menu once, before opening.
class PriceList:
    def __init__(self, menu: MenuSource):
        self._menu = menu
        self._prices: dict[str, int] | None = None

    def price_of(self, dish: str) -> int:
        if self._prices is None:
            self._prices = self._menu.prices()
        return self._prices[dish]
