import sqlite3


class OrderStore:
    def __init__(self, path):
        self._path = path

    def save(self, order_id, total):
        with sqlite3.connect(self._path) as conn:
            conn.execute("INSERT INTO orders (id, total) VALUES (?, ?)", (order_id, total))

    def total_of(self, order_id):
        with sqlite3.connect(self._path) as conn:
            row = conn.execute("SELECT total FROM orders WHERE id = ?", (order_id,)).fetchone()
        if row is None:
            return None
        return row[0]
