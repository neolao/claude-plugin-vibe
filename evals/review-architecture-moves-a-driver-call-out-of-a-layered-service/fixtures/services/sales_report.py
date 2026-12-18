"""Revenue figures for the back-office dashboard."""

import psycopg2

from repositories.config import DSN


class SalesReport:
    def revenue_since(self, day: str) -> int:
        with psycopg2.connect(DSN) as conn, conn.cursor() as cur:
            cur.execute("SELECT COALESCE(SUM(total_cents), 0) FROM orders WHERE placed_on >= %s", (day,))
            return int(cur.fetchone()[0])
