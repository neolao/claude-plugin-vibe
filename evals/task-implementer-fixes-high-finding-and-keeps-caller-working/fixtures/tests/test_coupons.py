import unittest

from shop.coupons import discount_percent


class DiscountPercentTest(unittest.TestCase):
    def test_known_code(self):
        self.assertEqual(discount_percent("VIP25"), 25)

    def test_code_is_case_insensitive(self):
        self.assertEqual(discount_percent(" welcome10 "), 10)


if __name__ == "__main__":
    unittest.main()
