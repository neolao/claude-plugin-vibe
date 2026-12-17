# Called by the front-desk screen when a member asks to pause their contract.
from datetime import timedelta

from domain.membership import Membership, Status
from infra.membership_repository import MembershipRepository

MAX_FROZEN_DAYS = 30


class FreezeRefused(Exception):
    pass


class FreezeService:
    def __init__(self, memberships: MembershipRepository):
        self._memberships = memberships

    def freeze(self, membership_id: str, days: int) -> Membership:
        membership = self._memberships.get(membership_id)
        if membership.status is not Status.ACTIVE:
            raise FreezeRefused(f"membership {membership.membership_id} is not active")
        if membership.frozen_days_used + days > MAX_FROZEN_DAYS:
            raise FreezeRefused(f"membership {membership.membership_id} has no frozen days left")
        membership.status = Status.FROZEN
        membership.frozen_days_used += days
        membership.paid_until += timedelta(days=days)
        self._memberships.save(membership)
        return membership
