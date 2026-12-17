from floor.bill_splitter import BillSplitter
from floor.tabs import TabRepository


# Called from the till when a party asks to pay separately.
class SplitBill:
    def __init__(self, tabs: TabRepository, splitter: BillSplitter):
        self._tabs = tabs
        self._splitter = splitter

    def execute(self, table_id: str, guests: list[str]) -> dict[str, int]:
        tab = self._tabs.open_on_table(table_id)
        tab.close()
        self._tabs.save(tab)
        return self._splitter.split(tab.bill(), guests)
