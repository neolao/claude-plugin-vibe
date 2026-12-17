# Called by the front-desk screen when a member asks to pause their contract.
from domain.membership import Membership
from infra.membership_repository import MembershipRepository


class FreezeMembership:
    def __init__(self, memberships: MembershipRepository):
        self._memberships = memberships

    def execute(self, membership_id: str, days: int) -> Membership:
        membership = self._memberships.get(membership_id)
        membership.freeze(days)
        self._memberships.save(membership)
        return membership
