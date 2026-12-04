"""Invoice totals. Called when an invoice is rendered as PDF."""
VAT_RATE = 0.2


def total_incl_vat(lines):
    net = sum(line["unit_price"] * line["quantity"] for line in lines)
    return round(net * (1 + VAT_RATE), 2)
