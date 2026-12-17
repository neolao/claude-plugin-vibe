async def plans(db):
    return await db.fetch("SELECT id, name, unit_price_cents FROM plans")


async def usage_events_after(db, last_id, limit):
    return await db.fetch(
        "SELECT id, account_id, plan_id, units, at FROM usage_events "
        "WHERE id > $1 ORDER BY id LIMIT $2",
        last_id,
        limit,
    )
