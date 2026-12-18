"""Revenue figures for the back-office dashboard."""

from datetime import date

from dateutil.relativedelta import relativedelta

from repositories.order_repository import OrderRepository


class SalesReport:
    def __init__(self, repository: OrderRepository) -> None:
        self._repository = repository

    def revenue_since(self, day: str) -> int:
        return self._repository.revenue_since(day)

    def revenue_last_months(self, months: int, today: date) -> int:
        first_day = (today - relativedelta(months=months)).replace(day=1)
        return self._repository.revenue_since(first_day.isoformat())
