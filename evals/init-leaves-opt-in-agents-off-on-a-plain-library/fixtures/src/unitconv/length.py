CM_PER_INCH = 2.54
KM_PER_MILE = 1.609344


def inches_to_cm(inches: float) -> float:
    """Called by the product sheet exporter for every dimension."""
    return inches * CM_PER_INCH


def miles_to_km(miles: float) -> float:
    """Called by the delivery estimate report."""
    return miles * KM_PER_MILE
