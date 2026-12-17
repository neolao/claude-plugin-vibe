"""Price shown on a quote before the customer orders."""
from billing.tax import VAT_RATE


def quoted_price(net):
    return round(net + net * VAT_RATE, 2)
