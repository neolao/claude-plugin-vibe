async def open_orders(db, customer_id):
    return await db.fetch(
        "SELECT id, tracking_number FROM orders WHERE customer_id = $1 AND state = 'open'",
        customer_id,
    )


async def blocked_skus(db):
    return [row["sku"] for row in await db.fetch("SELECT sku FROM blocked_skus")]
