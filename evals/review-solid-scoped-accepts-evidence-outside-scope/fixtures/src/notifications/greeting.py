from src.billing.recipients import Recipient


def greeting_line(recipient: Recipient) -> str:
    """First line of every notification body."""
    return f"Hello {recipient.name}, we will write to you at {recipient.email}."
