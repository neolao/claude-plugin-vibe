def mark_paid(order):
    order["status"] = "paid"
    return order
