"""Supplier delivery files. Called when a delivery note is uploaded."""

import csv


class CsvService:
    def __init__(self, delimiter=";"):
        self._delimiter = delimiter

    def read_deliveries(self, path):
        with open(path, newline="") as delivery_file:
            reader = csv.DictReader(delivery_file, delimiter=self._delimiter)
            return [(row["product_id"], int(row["quantity"])) for row in reader]
