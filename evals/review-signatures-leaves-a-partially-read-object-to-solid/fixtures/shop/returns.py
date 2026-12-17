from shop.labels import shipping_label


def return_slip(customer, reason):
    """Called from the returns form: the slip the customer puts in the parcel."""
    return f"{shipping_label(customer)}\n\nReturn reason: {reason}"
