"""Orders kept in the shop's PostgreSQL database."""


class OrderStore:
    def __init__(self, conn):
        self.conn = conn

    @classmethod
    def connect(cls, dsn):
        import psycopg2

        return cls(psycopg2.connect(dsn))

    def clear(self):
        with self.conn.cursor() as cur:
            cur.execute("DELETE FROM orders")
        self.conn.commit()

    def save(self, order_id, total):
        with self.conn.cursor() as cur:
            cur.execute("INSERT INTO orders (id, total) VALUES (%s, %s)", (order_id, total))
        self.conn.commit()

    def find(self, order_id):
        with self.conn.cursor() as cur:
            cur.execute("SELECT total FROM orders WHERE id = %s", (order_id,))
            row = cur.fetchone()
        return row[0] if row else None

    def close(self):
        self.conn.close()
