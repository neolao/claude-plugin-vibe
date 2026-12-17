"""Carriers the shop ships with."""
from enum import Enum


class Carrier(Enum):
    POST = "post"
    COURIER = "courier"
    PICKUP = "pickup"


def require_every_carrier(table, name):
    """Called at import time by each table keyed by carrier."""
    if set(table) != set(Carrier):
        raise RuntimeError(f"{name} must have exactly one entry per carrier")
