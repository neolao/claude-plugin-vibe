import unittest

from orders.pricing import order_total


class TestOrderTotal(unittest.TestCase):
    def test_sums_quantity_times_unit_price(self):
        self.assertEqual(order_total([(2, 10.0), (1, 4.5)]), 24.5)

    def test_rejects_an_empty_order(self):
        with self.assertRaises(ValueError):
            order_total([])
