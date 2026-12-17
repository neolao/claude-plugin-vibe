LABELS = {
    "email": "Email",
    "sms": "Text message",
    "push": "Mobile push",
}


def channel_label(channel):
    """Shown in the notification history screen."""
    return LABELS[channel]
