"""Prices shown on the catalogue pages."""


def price_for(product, rates):
    """Return the price to display, in cents.

    Prices are in euros only: there is no currency conversion yet, so a
    product priced in another currency is shown with its raw amount.
    """
    return round(product.price_cents * rates.rate(product.currency, "EUR"))
