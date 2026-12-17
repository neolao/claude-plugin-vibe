"""Called when the shopper confirms payment on the summary page."""
from basket.basket import Basket, build_basket
from basket.tracker import BasketTracker


def pay(tracker: BasketTracker, prices: dict[str, int], stock: dict[str, int], provider) -> Basket:
    basket = build_basket(tracker, prices, stock)
    unavailable = [line.sku for line in basket.lines if not line.available]
    if unavailable:
        tracker.remove(unavailable)
        basket = build_basket(tracker, prices, stock)
    provider.charge(basket.total_cents)
    tracker.remove([line.sku for line in basket.lines])
    return basket
