from datetime import date
from enum import Enum


class Status(Enum):
    ACTIVE = "active"
    FROZEN = "frozen"
    CANCELLED = "cancelled"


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
        self.paid_until = paid_until
        self.status = status
        self.frozen_days_used = frozen_days_used

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Membership) and other.membership_id == self.membership_id

    def __hash__(self) -> int:
        return hash(self.membership_id)
