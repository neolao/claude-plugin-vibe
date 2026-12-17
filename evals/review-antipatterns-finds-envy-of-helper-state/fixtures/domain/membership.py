from datetime import date, timedelta
from enum import Enum

MAX_FROZEN_DAYS = 30


class Status(Enum):
    ACTIVE = "active"
    FROZEN = "frozen"
    CANCELLED = "cancelled"


class FreezeRefused(Exception):
    pass


class Membership:
    """A member's contract with the gym. Loaded and saved through MembershipRepository."""

    def __init__(
        self,
        membership_id: str,
        member_id: str,
        paid_until: date,
        status: Status = Status.ACTIVE,
        frozen_days_used: int = 0,
    ):
        self.membership_id = membership_id
        self.member_id = member_id
        self._paid_until = paid_until
        self._status = status
        self._frozen_days_used = frozen_days_used

    @property
    def paid_until(self) -> date:
        return self._paid_until

    @property
    def status(self) -> Status:
        return self._status

    @property
    def frozen_days_used(self) -> int:
        return self._frozen_days_used

    def freeze(self, days: int) -> None:
        if self._status is not Status.ACTIVE:
            raise FreezeRefused(f"membership {self.membership_id} is not active")
        if self._frozen_days_used + days > MAX_FROZEN_DAYS:
            raise FreezeRefused(f"membership {self.membership_id} has no frozen days left")
        self._status = Status.FROZEN
        self._frozen_days_used += days
        self._paid_until += timedelta(days=days)

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Membership) and other.membership_id == self.membership_id

    def __hash__(self) -> int:
        return hash(self.membership_id)
