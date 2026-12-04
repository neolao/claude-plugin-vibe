"""Prints the pickups of the day, run by hand from the front desk."""

import csv
import sys
from datetime import date


def read_rows(path):
    with open(path, newline="") as handle:
        return list(csv.DictReader(handle))


def rows_for(rows, day):
    return [row for row in rows if row["day"] == day.isoformat()]


if __name__ == "__main__":
    for row in rows_for(read_rows(sys.argv[1]), date.today()):
        print(row["reference"], row["weight_kg"])
