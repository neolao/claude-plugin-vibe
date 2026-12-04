"""Reads the nightly export of the warehouse."""

import csv


def read_levels(path):
    with open(path, newline="") as handle:
        return {row["sku"]: int(row["quantity"]) for row in csv.DictReader(handle)}
