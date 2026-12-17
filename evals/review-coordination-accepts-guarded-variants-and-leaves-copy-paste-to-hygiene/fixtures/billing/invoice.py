"""Invoice totals; called when an order is paid."""
from billing.tax import VAT_RATE


def invoice_totals(net):
    vat = round(net * VAT_RATE, 2)
    return {"net": net, "vat": vat, "gross": round(net + vat, 2)}
