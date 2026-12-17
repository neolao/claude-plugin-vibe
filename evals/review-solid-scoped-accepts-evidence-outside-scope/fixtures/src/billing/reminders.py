from src.billing.gateway import SmsGatewayClient


class ReminderJob:
    """Run nightly by the scheduler."""

    def __init__(self):
        self.client = SmsGatewayClient()

    def remind(self, number: str, text: str) -> None:
        self.client.post(number, text)
