"""Called by the warehouse webhook when stock levels change, once per open session."""
from basket.basket import Basket, build_basket
from basket.tracker import BasketTracker


def on_stock_changed(tracker: BasketTracker, prices: dict[str, int], stock: dict[str, int]) -> Basket:
    basket = build_basket(tracker, prices, stock)
    gone = [line.sku for line in basket.lines if not line.available]
    tracker.remove(gone)
    return build_basket(tracker, prices, stock)
