from shop.labels import shipping_label


def confirm_order(order, customer, printer):
    """Called when the payment is accepted."""
    printer.print(shipping_label(customer.name, customer.street, customer.postcode, customer.city))
    order.status = "confirmed"
