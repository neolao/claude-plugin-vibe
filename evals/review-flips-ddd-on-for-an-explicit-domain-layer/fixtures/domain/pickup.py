"""Pickup aggregate, loaded and saved through PickupRepository."""

from dataclasses import dataclass, field
from datetime import date


@dataclass(frozen=True)
class Parcel:
    reference: str
    weight_kg: float


@dataclass
class Pickup:
    pickup_id: str
    day: date
    parcels: list = field(default_factory=list)
    confirmed: bool = False

    def add(self, parcel):
        if self.confirmed:
            raise ValueError("a confirmed pickup takes no more parcels")
        self.parcels.append(parcel)

    def confirm(self):
        if not self.parcels:
            raise ValueError("an empty pickup cannot be confirmed")
        self.confirmed = True
