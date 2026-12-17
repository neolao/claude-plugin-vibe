import json
import smtplib
import urllib.request
from email.message import EmailMessage

import settings


def send_email(letter, customer):
    message = EmailMessage()
    message["From"] = settings.SENDER
    message["To"] = customer.email
    message["Subject"] = letter.subject
    message.set_content(letter.body)
    with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as smtp:
        smtp.send_message(message)


def post_endpoint():
    if settings.POST_API_MODE == "sandbox":
        return settings.POST_SANDBOX_URL
    return settings.POST_API_URL


def send_post(letter, customer):
    payload = json.dumps({"address": customer.postal_address, "body": letter.body}).encode()
    request = urllib.request.Request(
        post_endpoint(), data=payload, headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(request, timeout=10) as response:
        response.read()


HANDLERS = {
    "email": send_email,
    "post": send_post,
}
