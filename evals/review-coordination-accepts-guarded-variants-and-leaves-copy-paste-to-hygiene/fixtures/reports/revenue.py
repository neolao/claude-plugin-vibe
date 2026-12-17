"""Monthly revenue export for the accounting team; run by the month-end job."""
import csv

from billing.tax import VAT_RATE


def write_revenue(path, months):
    with open(path, "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["month", "net", "vat"])
        for month in months:
            writer.writerow([month.label, month.net, round(month.net * VAT_RATE, 2)])
