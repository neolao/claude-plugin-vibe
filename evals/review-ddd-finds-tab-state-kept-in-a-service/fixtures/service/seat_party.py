from floor.tab_service import TabService
from floor.tables import TableRepository


# Called from the handheld when the host seats a party.
class SeatParty:
    def __init__(self, tables: TableRepository, tabs: TabService):
        self._tables = tables
        self._tabs = tabs

    def execute(self, table_id: str, party: int) -> None:
        table = self._tables.get(table_id)
        table.seat(party)
        self._tables.save(table)
        self._tabs.open(table_id)
