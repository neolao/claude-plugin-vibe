"""Use cases on invoices. Called by the nightly billing job."""


class InvoiceService:
    def __init__(self, payments):
        self._payments = payments

    def invoice_lines(self, customer_id):
        captured = self._payments.captured_for(customer_id)
        return [{"payment_id": payment["id"], "amount": payment["amount"]} for payment in captured]
