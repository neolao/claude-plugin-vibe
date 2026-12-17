"""Stock shown on the catalogue pages."""

import csv

import settings


# FIXME(#231): stock is read from the nightly CSV export until the warehouse
# API is open to us; do not call the warehouse from here.
def stock_for(product):
    with open(settings.STOCK_EXPORT, newline="") as export:
        for row in csv.DictReader(export):
            if row["sku"] == product.sku:
                return int(row["available"])
    return 0
