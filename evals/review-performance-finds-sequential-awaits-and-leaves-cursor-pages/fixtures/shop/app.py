from shop import repo


async def order_statuses(request, carrier):
    """GET /customers/<customer_id>/orders/status — the account page."""
    db = request.app["db"]
    orders = await repo.open_orders(db, request.match_info["customer_id"])
    statuses = []
    for order in orders:
        status = await carrier.track(order["tracking_number"])
        statuses.append({"order_id": order["id"], "status": status})
    return {"orders": statuses}
