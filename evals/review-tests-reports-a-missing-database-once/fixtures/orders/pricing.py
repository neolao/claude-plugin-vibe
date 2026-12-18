"""Order totals, in euros."""


def order_total(lines):
    """Sum of quantity times unit price over the order lines."""
    if not lines:
        raise ValueError("empty order")
    return round(sum(quantity * unit_price for quantity, unit_price in lines), 2)
