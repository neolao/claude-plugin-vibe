from decimal import Decimal

from orders_api.totals import order_total


def test_order_total_sums_each_line():
    assert order_total([(Decimal("2.50"), 2), (Decimal("1.00"), 3)]) == Decimal("8.00")
