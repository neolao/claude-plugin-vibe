from quota import usage


def close_period(tenant_id):
    """Scheduled at the end of the billing period, once per tenant."""
    usage.report(tenant_id)
