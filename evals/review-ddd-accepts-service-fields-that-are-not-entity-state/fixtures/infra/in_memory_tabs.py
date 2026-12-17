from floor.tab import Tab


class NoOpenTab(Exception):
    pass


# Used by the till: tabs are kept for the evening and dropped at closing time.
class InMemoryTabRepository:
    def __init__(self):
        self._tabs_by_table: dict[str, Tab] = {}

    def open_on_table(self, table_id: str) -> Tab:
        try:
            return self._tabs_by_table[table_id]
        except KeyError:
            raise NoOpenTab(table_id) from None

    def save(self, tab: Tab) -> None:
        self._tabs_by_table[tab.table_id] = tab
