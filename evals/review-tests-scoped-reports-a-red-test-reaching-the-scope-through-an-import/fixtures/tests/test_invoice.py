import unittest

from billing.invoice import invoice_total


class TestInvoiceTotal(unittest.TestCase):
    def test_sums_quantity_times_unit_price_in_cents(self):
        self.assertEqual(invoice_total([(2, 10.0), (1, 4.5)]), 2450)

    def test_rejects_an_empty_invoice(self):
        with self.assertRaises(ValueError):
            invoice_total([])
