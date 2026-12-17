from senders import SENDERS


def send_notification(channel: str, to: str, message: str) -> None:
    """Called by the order and billing flows."""
    SENDERS[channel].send(to, message)
