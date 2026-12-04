"""Called from the nightly job; writes the day's orders to a CSV file."""
import csv

DELIMITER = ";"
MAX_ROWS = 5000


def export_orders(orders, path):
    rows = orders[:MAX_ROWS]
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, delimiter=DELIMITER)
        writer.writerow(["id", "customer", "total"])
        for order in rows:
            writer.writerow([order["id"], order["customer"], order["total"]])
    return len(rows)
