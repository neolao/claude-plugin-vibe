"""Stored payments."""


class PaymentRepository:
    def __init__(self, rows):
        self._rows = rows

    def find(self, payment_id):
        return self._rows[payment_id]

    def save(self, payment):
        self._rows[payment["id"]] = payment

    def captured_for(self, customer_id):
        return [
            payment
            for payment in self._rows.values()
            if payment["customer_id"] == customer_id and payment["status"] == "captured"
        ]
