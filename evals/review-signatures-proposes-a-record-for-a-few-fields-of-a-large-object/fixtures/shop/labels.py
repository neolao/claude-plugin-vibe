def shipping_label(name, street, postcode, city):
    """Text printed on a parcel label."""
    return f"{name}\n{street}\n{postcode} {city}"
