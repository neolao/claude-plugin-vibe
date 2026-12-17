from quota import usage


def handle_call(request):
    """Runs on a server thread for every billable API call."""
    usage.record(request.tenant_id, request.headers.get("X-Units", "1"))
    return {"status": "accepted"}
