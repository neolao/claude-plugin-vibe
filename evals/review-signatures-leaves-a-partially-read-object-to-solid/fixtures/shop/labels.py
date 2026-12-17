def shipping_label(customer):
    """Text printed on a parcel label."""
    return f"{customer.name}\n{customer.street}\n{customer.postcode} {customer.city}"
