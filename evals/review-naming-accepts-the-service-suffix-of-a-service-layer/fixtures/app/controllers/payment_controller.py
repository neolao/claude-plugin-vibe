"""HTTP handlers of the payment routes."""


class PaymentController:
    def __init__(self, payment_service, refund_service):
        self._payment_service = payment_service
        self._refund_service = refund_service

    def post_capture(self, request):
        return self._payment_service.capture(request["payment_id"])

    def post_refund(self, request):
        return self._refund_service.refund(request["payment_id"], request["amount"])
