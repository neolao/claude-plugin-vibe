"""Application wiring."""

from controllers.orders_controller import OrdersController
from controllers.reports_controller import ReportsController
from repositories.order_repository import OrderRepository
from services.order_service import OrderService
from services.sales_report import SalesReport


def build_controllers() -> tuple[OrdersController, ReportsController]:
    repository = OrderRepository()
    return OrdersController(OrderService(repository)), ReportsController(SalesReport(repository))
