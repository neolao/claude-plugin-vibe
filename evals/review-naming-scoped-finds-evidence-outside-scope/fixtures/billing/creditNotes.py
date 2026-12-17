"""Credit notes issued against an invoice. Called from the refund flow."""

from billing.invoices import amount_due


def credit_note_for(invoice, reason):
    return {"invoice_id": invoice["id"], "amount": amount_due(invoice), "reason": reason}
