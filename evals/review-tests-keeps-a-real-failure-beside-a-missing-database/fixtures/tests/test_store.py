import unittest

from orders.store import OrderStore


class TestOrderStore(unittest.TestCase):
    def setUp(self):
        self.store = OrderStore.connect("dbname=shop_test host=localhost")
        self.store.clear()

    def tearDown(self):
        self.store.close()

    def test_saved_order_is_found_by_id(self):
        self.store.save(1, 24.5)
        self.assertEqual(self.store.find(1), 24.5)

    def test_unknown_id_is_not_found(self):
        self.assertIsNone(self.store.find(999))

    def test_each_order_keeps_its_own_total(self):
        self.store.save(1, 24.5)
        self.store.save(2, 9.0)
        self.assertEqual(self.store.find(1), 24.5)
