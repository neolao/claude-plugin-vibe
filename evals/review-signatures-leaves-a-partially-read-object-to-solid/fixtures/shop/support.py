from shop.delivery import delivery_estimate
from shop.labels import shipping_label


def resend_label(customer, printer):
    """Called by a support agent when a label was lost or damaged."""
    printer.print(shipping_label(customer))


def new_estimate(customer, replacement_carrier, clock):
    """Called by a support agent when a parcel is sent again with another carrier."""
    return delivery_estimate(customer.postcode, replacement_carrier, clock.now())
