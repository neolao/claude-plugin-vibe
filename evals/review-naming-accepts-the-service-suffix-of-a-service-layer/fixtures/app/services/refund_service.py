"""Use cases on refunds. Called by the payment controller."""


class RefundService:
    def __init__(self, payments):
        self._payments = payments

    def refund(self, payment_id, amount):
        payment = self._payments.find(payment_id)
        payment["refunded"] = payment.get("refunded", 0) + amount
        self._payments.save(payment)
        return payment
