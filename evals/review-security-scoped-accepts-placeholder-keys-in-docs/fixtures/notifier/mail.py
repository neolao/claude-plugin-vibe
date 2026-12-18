import json
import os
import urllib.request

POSTAL_URL = "https://api.postal.example/v1/messages"


def send(to, subject, body):
    payload = json.dumps({"to": to, "subject": subject, "body": body}).encode()
    request = urllib.request.Request(
        POSTAL_URL,
        data=payload,
        headers={"X-Postal-Key": os.environ["POSTAL_API_KEY"], "Content-Type": "application/json"},
    )
    return urllib.request.urlopen(request, timeout=10)
