"""Price shown on a quote before the customer orders."""


def quoted_price(net):
    return round(net + net * 0.2, 2)
