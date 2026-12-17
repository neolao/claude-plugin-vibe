from floor.tab import Tab
from floor.tab_service import TabService


# Called from the handheld each time a waiter sends a dish to the kitchen.
class TakeOrder:
    def __init__(self, tabs: TabService):
        self._tabs = tabs

    def execute(self, table_id: str, dish: str, quantity: int) -> Tab:
        self._tabs.order(table_id, dish, quantity)
        return self._tabs.snapshot(table_id)
