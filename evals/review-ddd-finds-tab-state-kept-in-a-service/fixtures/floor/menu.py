# Loaded once at start-up from the menu the kitchen publishes each morning.
class Menu:
    def __init__(self, dishes: dict[str, tuple[str, int]]):
        self._dishes = dict(dishes)

    def price_of(self, dish: str) -> int:
        return self._dishes[dish][1]

    def course_of(self, dish: str) -> str:
        return self._dishes[dish][0]
