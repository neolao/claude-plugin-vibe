from senders import SENDERS


def known_channels() -> list[str]:
    """Fills the channel filter of the notification history screen."""
    return sorted(SENDERS)
