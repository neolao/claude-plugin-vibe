from floor.menu import Menu
from floor.tab import Tab
from floor.tab_service import TabService


# Called from the handheld when the manager takes a whole course off a tab.
class CompCourse:
    def __init__(self, tabs: TabService, menu: Menu):
        self._tabs = tabs
        self._menu = menu

    def execute(self, table_id: str, course: str) -> Tab:
        tab = self._tabs.snapshot(table_id)
        dishes = [
            line.dish for line in tab.lines if self._menu.course_of(line.dish) == course
        ]
        self._tabs.void(table_id, dishes)
        return self._tabs.snapshot(table_id)
