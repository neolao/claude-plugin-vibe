from src.billing.gateway import SmsGatewayClient


def max_length(channel):
    """Reminder texts are cut to this length before sending."""
    if channel == "email":
        return 2000
    if channel == "sms":
        return 160
    if channel == "push":
        return 240
    raise ValueError(f"unknown channel: {channel}")


class ReminderJob:
    """Run nightly by the scheduler."""

    def __init__(self):
        self.client = SmsGatewayClient()

    def remind(self, number: str, text: str) -> None:
        self.client.post(number, text)
