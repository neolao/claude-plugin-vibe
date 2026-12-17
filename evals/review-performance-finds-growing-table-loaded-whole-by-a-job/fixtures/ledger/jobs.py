import json

from ledger import repo


async def nightly_snapshot(db, warehouse):
    """Registered in worker.py; runs every night at 03:00."""
    prices = {plan["id"]: plan["unit_price_cents"] for plan in await repo.plans(db)}
    events = await repo.usage_events(db)
    lines = []
    for event in events:
        lines.append(
            json.dumps(
                {
                    "id": event["id"],
                    "account_id": event["account_id"],
                    "at": event["at"].isoformat(),
                    "amount_cents": event["units"] * prices[event["plan_id"]],
                }
            )
        )
    await warehouse.put("usage/snapshot.jsonl", "\n".join(lines))
