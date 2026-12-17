import urllib.request


class SmsGatewayClient:
    """HTTP client of the SMS provider."""

    def post(self, number: str, text: str) -> None:
        urllib.request.urlopen(f"https://sms.example.com/send?to={number}", data=text.encode())
