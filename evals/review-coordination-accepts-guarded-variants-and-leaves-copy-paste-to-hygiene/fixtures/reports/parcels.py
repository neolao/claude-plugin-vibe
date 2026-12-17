"""Weekly parcel export for the warehouse; run by the Monday job."""
import csv

from shipping.rates import shipping_price


def write_parcels(path, parcels):
    with open(path, "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["parcel", "carrier", "price"])
        for parcel in parcels:
            writer.writerow([parcel.number, parcel.carrier.value, shipping_price(parcel.carrier)])
