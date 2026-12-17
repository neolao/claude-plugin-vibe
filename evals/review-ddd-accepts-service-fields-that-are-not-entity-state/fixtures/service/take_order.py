from floor.price_list import PriceList
from floor.tab import Bill
from floor.tabs import TabRepository


# Called from the handheld each time a waiter sends a dish to the kitchen.
class TakeOrder:
    def __init__(self, tabs: TabRepository, prices: PriceList):
        self._tabs = tabs
        self._prices = prices

    def execute(self, table_id: str, dish: str, quantity: int) -> Bill:
        tab = self._tabs.open_on_table(table_id)
        tab.order(dish, quantity, self._prices.price_of(dish))
        self._tabs.save(tab)
        return tab.bill()
