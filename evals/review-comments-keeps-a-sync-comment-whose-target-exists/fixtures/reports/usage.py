"""Rows of the monthly usage sheet; called from the reporting job."""

# same order as COLUMNS in reports/csv_writer.py
FIELDS = ("owner", "file_count", "total_mb")


def rows(usages):
    return [tuple(getattr(usage, field) for field in FIELDS) for usage in usages]
