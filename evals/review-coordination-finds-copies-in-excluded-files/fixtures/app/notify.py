"""Customer e-mails of the invoice flow; called from the nightly invoice job."""
import json
from pathlib import Path

_CATALOGUE = json.loads(
    (Path(__file__).resolve().parent.parent / "locales" / "en.json").read_text()
)


def _text(key, **values):
    return _CATALOGUE[key].format(**values)


def invoice_sent(number):
    return _text("invoice.sent", number=number)


def invoice_overdue(number, days):
    return _text("invoice.overdue", number=number, days=days)


def invoice_refunded(number):
    return _text("invoice.refunded", number=number)
