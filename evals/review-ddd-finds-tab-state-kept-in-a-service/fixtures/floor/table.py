class TableTaken(Exception):
    pass


class PartyTooLarge(Exception):
    pass


class Table:
    def __init__(self, table_id: str, seats: int):
        self.table_id = table_id
        self._seats = seats
        self._party = 0

    @property
    def is_free(self) -> bool:
        return self._party == 0

    def seat(self, party: int) -> None:
        if self._party:
            raise TableTaken(self.table_id)
        if party > self._seats:
            raise PartyTooLarge(self.table_id)
        self._party = party

    def free(self) -> None:
        self._party = 0

    def __eq__(self, other) -> bool:
        return isinstance(other, Table) and other.table_id == self.table_id

    def __hash__(self) -> int:
        return hash(self.table_id)
