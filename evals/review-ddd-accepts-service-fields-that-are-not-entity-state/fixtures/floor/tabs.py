from typing import Protocol

from floor.tab import Tab


class TabRepository(Protocol):
    def open_on_table(self, table_id: str) -> Tab: ...

    def save(self, tab: Tab) -> None: ...
