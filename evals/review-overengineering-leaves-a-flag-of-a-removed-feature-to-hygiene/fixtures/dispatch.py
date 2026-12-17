import settings
from channels import HANDLERS


def channels_for(customer):
    """Called for every statement run, once per customer."""
    channels = ["email"]
    if customer.postal_address:
        channels.append("post")
    if settings.FAX_ENABLED and customer.fax_number:
        channels.append("fax")
    return channels


def dispatch(letter, customer):
    for channel in channels_for(customer):
        HANDLERS[channel](letter, customer)
