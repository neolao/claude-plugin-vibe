"""Writes the monthly usage sheet; called from the reporting job."""
import csv

from reports.usage import FIELDS, rows


def write(usages, stream):
    writer = csv.writer(stream)
    writer.writerow(FIELDS)
    writer.writerows(rows(usages))
