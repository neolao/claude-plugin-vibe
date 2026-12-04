"""In-memory store used by the command-line entry point."""


class MemoryPickupRepository:
    def __init__(self):
        self._pickups = {}

    def get(self, pickup_id):
        return self._pickups[pickup_id]

    def save(self, pickup):
        self._pickups[pickup.pickup_id] = pickup
