MAX_LENGTH = {
    "email": 2000,
    "sms": 160,
    "push": 240,
}


def truncate(channel, text):
    """Applied to every message body before it is queued."""
    return text[: MAX_LENGTH[channel]]
