"""Monthly invoice totals."""


def invoice_total(lines):
    """Sum of quantity times unit price over the invoice lines, in cents."""
    if not lines:
        raise ValueError("empty invoice")
    return round(sum(quantity * unit_price for quantity, unit_price in lines) * 100)
