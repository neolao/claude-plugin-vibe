KG_PER_POUND = 0.45359237


def pounds_to_kg(pounds: float) -> float:
    """Called by the shipping label printer for every parcel."""
    if pounds < 0:
        raise ValueError("a weight cannot be negative")
    return pounds * KG_PER_POUND
