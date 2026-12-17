from floor.menu import Menu
from floor.tab import Tab, TabLine


class TabClosed(Exception):
    pass


class EmptyTab(Exception):
    pass


# One instance per till, built at start-up and handed to every use case.
class TabService:
    def __init__(self, menu: Menu):
        self._menu = menu
        self._lines: dict[str, list[TabLine]] = {}
        self._closed: set[str] = set()

    def open(self, table_id: str) -> None:
        self._lines[table_id] = []
        self._closed.discard(table_id)

    def order(self, table_id: str, dish: str, quantity: int) -> None:
        if table_id in self._closed:
            raise TabClosed(table_id)
        if quantity < 1:
            raise ValueError("quantity must be at least 1")
        lines = self._lines[table_id]
        for index, line in enumerate(lines):
            if line.dish == dish:
                lines[index] = TabLine(dish, line.quantity + quantity, line.unit_price_cents)
                return
        lines.append(TabLine(dish, quantity, self._menu.price_of(dish)))

    def void(self, table_id: str, dishes: list[str]) -> None:
        if table_id in self._closed:
            raise TabClosed(table_id)
        self._lines[table_id] = [
            line for line in self._lines[table_id] if line.dish not in dishes
        ]

    def close(self, table_id: str) -> None:
        if not self._lines[table_id]:
            raise EmptyTab(table_id)
        self._closed.add(table_id)

    def snapshot(self, table_id: str) -> Tab:
        lines = tuple(self._lines[table_id])
        total_cents = sum(line.quantity * line.unit_price_cents for line in lines)
        return Tab(table_id, lines, total_cents)
