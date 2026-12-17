async def plans(db):
    return await db.fetch("SELECT id, name, unit_price_cents FROM plans")


async def usage_events(db):
    return await db.fetch(
        "SELECT id, account_id, plan_id, units, at FROM usage_events ORDER BY id"
    )
