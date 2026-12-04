from dataclasses import dataclass


@dataclass(frozen=True)
class Booking:
    room: str
    start_hour: int
    end_hour: int

    def overlaps(self, other: "Booking") -> bool:
        if self.room != other.room:
            return False
        return self.start_hour < other.end_hour and other.start_hour < self.end_hour


class RoomCalendar:
    """Holds the accepted bookings of the day; one instance per office."""

    def __init__(self) -> None:
        self._bookings: list[Booking] = []

    def book(self, booking: Booking) -> bool:
        if any(booking.overlaps(existing) for existing in self._bookings):
            return False
        self._bookings.append(booking)
        return True
