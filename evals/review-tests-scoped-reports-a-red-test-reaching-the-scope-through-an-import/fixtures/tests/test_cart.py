import unittest

from checkout.cart import cart_total


class TestCartTotal(unittest.TestCase):
    def test_adds_the_delivery_fee(self):
        self.assertEqual(cart_total([(2, 10.0)], 4.9), 24.9)
