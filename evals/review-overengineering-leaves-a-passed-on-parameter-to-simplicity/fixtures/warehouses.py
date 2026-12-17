from http_json import fetch_json


def load_warehouses():
    """Called by the inventory export to label each stock row with its warehouse."""
    return fetch_json("https://wms.example.org/api/warehouses", timeout=10)
