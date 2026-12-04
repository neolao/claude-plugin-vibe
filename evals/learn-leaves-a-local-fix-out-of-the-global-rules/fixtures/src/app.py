import csv
import sys


def render_cart(items):
    return [f"{item['name']} x{item['quantity']}" for item in items]


def export_csv(items, path="report.csv"):
    with open(path, "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["name", "quantity"])
        for item in items:
            writer.writerow([item["name"], item["quantity"]])


if __name__ == "__main__":
    for line in render_cart([{"name": sys.argv[1], "quantity": 1}]):
        print(line)
