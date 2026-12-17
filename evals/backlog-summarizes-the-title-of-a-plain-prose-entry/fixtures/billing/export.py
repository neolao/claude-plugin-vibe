"""CSV export of an invoice. Called from the download endpoint."""

import csv
import io

from billing.lines import Line


def header() -> list[str]:
    return ["label", "quantity", "unit_price", "amount"]


def export_csv(lines: list[Line], tax_rate: float) -> str:
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(header())
    for line in lines:
        gross = line.quantity * line.unit_price * (1 + tax_rate)
        writer.writerow(
            [line.label, line.quantity, line.unit_price,
             round(gross, 2)]
        )
    return buffer.getvalue()
