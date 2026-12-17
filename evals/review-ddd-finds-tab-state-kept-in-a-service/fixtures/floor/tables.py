from typing import Protocol

from floor.table import Table


class TableRepository(Protocol):
    def get(self, table_id: str) -> Table: ...

    def save(self, table: Table) -> None: ...
