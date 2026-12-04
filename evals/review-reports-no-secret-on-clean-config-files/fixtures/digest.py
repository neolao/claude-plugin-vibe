"""Daily digest, called once a day by the scheduler."""

import json
import os
import smtplib
from email.message import EmailMessage
from pathlib import Path

SETTINGS = json.loads(Path(__file__).with_name("settings.json").read_text())


def build(recipient, lines):
    message = EmailMessage()
    message["From"] = SETTINGS["sender"]
    message["To"] = recipient
    message["Subject"] = "Daily digest"
    message.set_content("\n".join(lines))
    return message


def send(recipient, lines):
    password = os.environ[SETTINGS["password_env"]]
    with smtplib.SMTP_SSL(SETTINGS["host"], SETTINGS["port"], timeout=10) as server:
        server.login(SETTINGS["user"], password)
        server.send_message(build(recipient, lines))
