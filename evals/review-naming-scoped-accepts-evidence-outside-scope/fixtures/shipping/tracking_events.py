"""Shipments and the carrier events received for them."""

from storage import db


def get_shipment(shipment_id):
    return db.row("shipments", shipment_id)
