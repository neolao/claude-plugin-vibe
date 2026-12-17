from floor.tab import Tab
from floor.tab_service import TabService
from floor.tables import TableRepository


# Called from the till when the party asks for the bill.
class PrintBill:
    def __init__(self, tables: TableRepository, tabs: TabService, printer):
        self._tables = tables
        self._tabs = tabs
        self._printer = printer

    def execute(self, table_id: str) -> Tab:
        self._tabs.close(table_id)
        tab = self._tabs.snapshot(table_id)
        self._printer.print_bill(tab)
        table = self._tables.get(table_id)
        table.free()
        self._tables.save(table)
        return tab
