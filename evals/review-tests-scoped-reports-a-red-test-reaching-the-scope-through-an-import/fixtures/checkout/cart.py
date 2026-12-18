"""Cart total shown to the customer at checkout, in euros."""

from billing.invoice import invoice_total


def cart_total(lines, delivery_fee):
    """Goods plus the delivery fee."""
    return invoice_total(lines) + delivery_fee
