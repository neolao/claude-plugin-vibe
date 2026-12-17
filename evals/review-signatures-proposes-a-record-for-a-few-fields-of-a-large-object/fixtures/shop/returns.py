from shop.labels import shipping_label


def return_slip(customer, reason):
    """Called from the returns form: the slip the customer puts in the parcel."""
    label = shipping_label(customer.name, customer.street, customer.postcode, customer.city)
    return f"{label}\n\nReturn reason: {reason}"
