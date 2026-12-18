import json
from pathlib import Path

ORDERS_DIR = Path("/var/lib/notifier/orders")


def load_order(order_id):
    if not order_id.isdigit():
        raise ValueError(f"order id must be digits: {order_id!r}")
    return json.loads((ORDERS_DIR / f"{order_id}.json").read_text())
