"""Called by the warehouse webhook when stock levels change, once per open session."""
from basket.basket import Basket
from basket.snapshot import BasketSnapshot


def on_stock_changed(basket: Basket, prices: dict[str, int], stock: dict[str, int]) -> BasketSnapshot:
    basket.drop_unavailable(stock)
    return basket.snapshot(prices)
