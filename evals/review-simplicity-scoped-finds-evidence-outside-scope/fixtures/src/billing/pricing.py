def is_overdue(invoice, today):
    """Called by the weekly dunning job before a reminder is sent."""
    if invoice["due_date"] < today:
        if invoice["paid"] == False:
            return True
        else:
            return False
    else:
        return False


def invoice_total(invoice):
    amounts = []
    for line in invoice["lines"]:
        amounts.append(line["amount"])
    total = sum(amounts)
    return total
