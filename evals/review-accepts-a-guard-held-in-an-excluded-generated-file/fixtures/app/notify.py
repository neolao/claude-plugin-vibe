"""Customer e-mails of the invoice flow; called from the nightly invoice job."""
import json
from pathlib import Path

SENT = "invoice.sent"
OVERDUE = "invoice.overdue"
REFUNDED = "invoice.refunded"
MESSAGE_KEYS = (SENT, OVERDUE, REFUNDED)

_CATALOGUE = json.loads(
    (Path(__file__).resolve().parent.parent / "locales" / "en.json").read_text()
)


def _text(key, **values):
    return _CATALOGUE[key].format(**values)


def invoice_sent(number):
    return _text(SENT, number=number)


def invoice_overdue(number, days):
    return _text(OVERDUE, number=number, days=days)


def invoice_refunded(number):
    return _text(REFUNDED, number=number)
