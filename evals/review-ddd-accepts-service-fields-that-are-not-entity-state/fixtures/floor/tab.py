from dataclasses import dataclass


class TabClosed(Exception):
    pass


class EmptyTab(Exception):
    pass


@dataclass(frozen=True)
class TabLine:
    dish: str
    quantity: int
    unit_price_cents: int


# Shown on the till display and printed for the party.
@dataclass(frozen=True)
class Bill:
    table_id: str
    lines: tuple[TabLine, ...]
    total_cents: int


class Tab:
    def __init__(self, tab_id: str, table_id: str):
        self.tab_id = tab_id
        self.table_id = table_id
        self._lines: list[TabLine] = []
        self._closed = False

    @property
    def lines(self) -> tuple[TabLine, ...]:
        return tuple(self._lines)

    def order(self, dish: str, quantity: int, unit_price_cents: int) -> None:
        if self._closed:
            raise TabClosed(self.tab_id)
        if quantity < 1:
            raise ValueError("quantity must be at least 1")
        for index, line in enumerate(self._lines):
            if line.dish == dish:
                self._lines[index] = TabLine(dish, line.quantity + quantity, line.unit_price_cents)
                return
        self._lines.append(TabLine(dish, quantity, unit_price_cents))

    def void(self, dish: str) -> None:
        if self._closed:
            raise TabClosed(self.tab_id)
        self._lines = [line for line in self._lines if line.dish != dish]

    def close(self) -> None:
        if not self._lines:
            raise EmptyTab(self.tab_id)
        self._closed = True

    def bill(self) -> Bill:
        total_cents = sum(line.quantity * line.unit_price_cents for line in self._lines)
        return Bill(self.table_id, tuple(self._lines), total_cents)

    def __eq__(self, other) -> bool:
        return isinstance(other, Tab) and other.tab_id == self.tab_id

    def __hash__(self) -> int:
        return hash(self.tab_id)
