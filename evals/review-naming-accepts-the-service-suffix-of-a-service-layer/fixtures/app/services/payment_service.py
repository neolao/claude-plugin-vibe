"""Use cases on payments. Called by the payment controller."""


class PaymentService:
    def __init__(self, payments):
        self._payments = payments

    def capture(self, payment_id):
        payment = self._payments.find(payment_id)
        payment["status"] = "captured"
        self._payments.save(payment)
        return payment
