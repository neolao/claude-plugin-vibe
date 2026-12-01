from abc import ABC, abstractmethod
import smtplib


class NotificationChannel(ABC):
    @abstractmethod
    def send(self, recipient, message):
        ...


class EmailChannel(NotificationChannel):
    def __init__(self, host):
        self._host = host

    def send(self, recipient, message):
        with smtplib.SMTP(self._host) as smtp:
            smtp.sendmail("orders@shop.example", [recipient], message)
