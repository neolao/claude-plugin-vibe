import sqlite3
from datetime import date

from domain.membership import Membership, Status


class MembershipNotFound(Exception):
    pass


class MembershipRepository:
    def __init__(self, conn: sqlite3.Connection):
        self._conn = conn

    def get(self, membership_id: str) -> Membership:
        row = self._conn.execute(
            "SELECT id, member_id, paid_until, status, frozen_days_used FROM memberships WHERE id = ?",
            (membership_id,),
        ).fetchone()
        if row is None:
            raise MembershipNotFound(membership_id)
        return Membership(row[0], row[1], date.fromisoformat(row[2]), Status(row[3]), row[4])

    def save(self, membership: Membership) -> None:
        self._conn.execute(
            "INSERT OR REPLACE INTO memberships (id, member_id, paid_until, status, frozen_days_used)"
            " VALUES (?, ?, ?, ?, ?)",
            (
                membership.membership_id,
                membership.member_id,
                membership.paid_until.isoformat(),
                membership.status.value,
                membership.frozen_days_used,
            ),
        )
        self._conn.commit()
