"""Invoice totals; called when an order is paid."""


def invoice_totals(net):
    vat = round(net * 0.2, 2)
    return {"net": net, "vat": vat, "gross": round(net + vat, 2)}
