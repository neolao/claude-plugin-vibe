"""Port the booking use case depends on."""

from typing import Protocol

from domain.pickup import Pickup


class PickupRepository(Protocol):
    def get(self, pickup_id: str) -> Pickup: ...

    def save(self, pickup: Pickup) -> None: ...
