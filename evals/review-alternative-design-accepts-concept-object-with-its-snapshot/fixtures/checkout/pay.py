"""Called when the shopper confirms payment on the summary page."""
from basket.basket import Basket
from basket.snapshot import BasketSnapshot


def pay(basket: Basket, prices: dict[str, int], stock: dict[str, int], provider) -> BasketSnapshot:
    basket.drop_unavailable(stock)
    charged = basket.snapshot(prices)
    provider.charge(charged.total_cents)
    basket.empty()
    return charged
