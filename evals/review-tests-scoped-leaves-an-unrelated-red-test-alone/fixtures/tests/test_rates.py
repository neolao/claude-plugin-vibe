import unittest

from shipping.rates import rate_for


class TestRateFor(unittest.TestCase):
    def test_eu_rate(self):
        self.assertEqual(rate_for("EU"), 8.9)

    def test_unknown_zone_is_refused(self):
        with self.assertRaises(KeyError):
            rate_for("MARS")
