import threading

import requests

from quota import settings

_lock = threading.Lock()
_used = {}  # tenant id -> units consumed this period


def record(tenant_id, raw_units):
    """Adds the units of one API call; `raw_units` is the X-Units header."""
    _lock.acquire()
    units = int(raw_units)
    _used[tenant_id] = _used.get(tenant_id, 0) + units
    _lock.release()


def report(tenant_id):
    """Pushes the tenant's counter to the billing service."""
    with _lock:
        units = _used.get(tenant_id, 0)
    response = requests.post(
        f"{settings.BILLING_URL}/usage/{tenant_id}",
        json={"units": units},
        timeout=settings.BILLING_TIMEOUT_S,
    )
    response.raise_for_status()
