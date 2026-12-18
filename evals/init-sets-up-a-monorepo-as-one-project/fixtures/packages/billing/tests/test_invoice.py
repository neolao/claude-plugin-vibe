from decimal import Decimal

from billing.invoice import invoice_total


def test_invoice_total_adds_tax():
    assert invoice_total([Decimal("10.00")], Decimal("0.20")) == Decimal("12.00")
