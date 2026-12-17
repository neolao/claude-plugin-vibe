from shop.labels import shipping_label


def resend_label(customer, printer):
    """Called by a support agent when a label was lost or damaged."""
    printer.print(shipping_label(customer.name, customer.street, customer.postcode, customer.city))
