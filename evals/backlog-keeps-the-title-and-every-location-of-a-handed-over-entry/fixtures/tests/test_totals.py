import unittest

from billing.lines import Line, line_amounts
from billing.totals import invoice_total


class TotalsTest(unittest.TestCase):
    def test_total_matches_sum_of_lines(self):
        lines = [Line("pen", 3, 0.335), Line("ink", 3, 0.335)]
        exact = sum(l.quantity * l.unit_price * 1.2 for l in lines)
        self.assertEqual(invoice_total(lines, 0.2, 0.0), round(exact, 2))

    def test_empty_invoice_is_zero(self):
        self.assertEqual(invoice_total([], 0.2, 0.0), 0.0)


if __name__ == "__main__":
    unittest.main()
