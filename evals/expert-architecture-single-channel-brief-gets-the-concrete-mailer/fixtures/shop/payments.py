"""Talks to the payment provider."""

import json
import urllib.request


class PaymentClient:
    def __init__(self, base_url: str):
        self._base_url = base_url

    def charge(self, customer_id: str, amount: float) -> str:
        return self._post("/charges", {"customer": customer_id, "amount": amount})["id"]

    def refund(self, payment_id: str, amount: float) -> None:
        self._post("/refunds", {"payment": payment_id, "amount": amount})

    def _post(self, path: str, payload: dict) -> dict:
        request = urllib.request.Request(
            self._base_url + path,
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(request, timeout=10) as response:
            return json.load(response)
