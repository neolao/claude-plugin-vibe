"""Turns a bank's CSV statement into transactions. Called by `ledger import`."""
import csv
from datetime import datetime


def read(path):
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            yield {
                "date": datetime.strptime(row["date"], "%d/%m/%Y").date(),
                "label": row["label"],
                "amount": row["amount"],
            }
