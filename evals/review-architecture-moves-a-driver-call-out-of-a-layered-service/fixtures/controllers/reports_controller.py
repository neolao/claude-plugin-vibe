"""HTTP handlers of the back-office reports."""

import json

from services.sales_report import SalesReport


class ReportsController:
    def __init__(self, report: SalesReport) -> None:
        self._report = report

    def get_revenue(self, since: str) -> tuple[int, bytes]:
        return 200, json.dumps({"since": since, "revenue_cents": self._report.revenue_since(since)}).encode()
