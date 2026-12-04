"""Prints the stock levels below their threshold, run by hand."""

import csv
import sys


def read_rows(path):
    with open(path, newline="") as handle:
        return list(csv.DictReader(handle))


def below_threshold(rows):
    return [row for row in rows if int(row["quantity"]) < int(row["threshold"])]


if __name__ == "__main__":
    for row in below_threshold(read_rows(sys.argv[1])):
        print(row["sku"], row["quantity"])
