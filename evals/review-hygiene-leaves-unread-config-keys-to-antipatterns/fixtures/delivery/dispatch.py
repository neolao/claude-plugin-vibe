"""Called from app.py once per statement."""

import settings
from delivery.channels import HANDLERS


def channels_for(customer):
    channels = ["email"]
    if customer.postal_address:
        channels.append("post")
    if settings.FAX_ENABLED:
        channels.append("fax")
    return channels


def dispatch(letter, customer):
    for name in channels_for(customer):
        HANDLERS[name](letter, customer)
