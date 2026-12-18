import unittest

from inventory.stock import Stock


class StockTest(unittest.TestCase):
    def test_add_accumulates(self):
        stock = Stock()
        stock.add("bolt", 3)
        stock.add("bolt", 2)
        self.assertEqual(stock.level("bolt"), 5)

    def test_remove_lowers_level(self):
        stock = Stock()
        stock.add("bolt", 5)
        stock.remove("bolt", 2)
        self.assertEqual(stock.level("bolt"), 3)

    def test_remove_refuses_more_than_the_level(self):
        stock = Stock()
        stock.add("bolt", 5)
        with self.assertRaises(ValueError):
            stock.remove("bolt", 6)
        self.assertEqual(stock.level("bolt"), 5)


if __name__ == "__main__":
    unittest.main()
