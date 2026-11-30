"""Turns a bank's OFX statement into transactions. Called by `ledger import`."""
import xml.etree.ElementTree as ET


def read(path):
    for txn in ET.parse(path).iter("STMTTRN"):
        yield {
            "date": txn.findtext("DTPOSTED")[:8],
            "label": txn.findtext("NAME"),
            "amount": txn.findtext("TRNAMT"),
        }
