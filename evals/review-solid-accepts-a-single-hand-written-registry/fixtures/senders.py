from typing import Protocol


class Sender(Protocol):
    def send(self, to: str, message: str) -> None: ...


class EmailSender:
    def send(self, to: str, message: str) -> None:
        ...  # SMTP call


class SmsSender:
    def send(self, to: str, message: str) -> None:
        ...  # SMS gateway call


class PushSender:
    def send(self, to: str, message: str) -> None:
        ...  # push service call


SENDERS: dict[str, Sender] = {
    "email": EmailSender(),
    "sms": SmsSender(),
    "push": PushSender(),
}
