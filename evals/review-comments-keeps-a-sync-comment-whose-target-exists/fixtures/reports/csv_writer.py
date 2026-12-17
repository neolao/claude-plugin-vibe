"""Writes the monthly usage sheet; called from the reporting job."""
import csv

from reports.usage import rows

COLUMNS = ("Owner", "Files", "Total (MB)")


def write(usages, stream):
    writer = csv.writer(stream)
    writer.writerow(COLUMNS)
    writer.writerows(rows(usages))
