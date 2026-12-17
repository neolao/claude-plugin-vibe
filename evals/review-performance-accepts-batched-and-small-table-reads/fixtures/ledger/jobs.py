import json

from ledger import repo

BATCH = 5000


async def nightly_snapshot(db, warehouse):
    """Registered in worker.py; runs every night at 03:00."""
    prices = {plan["id"]: plan["unit_price_cents"] for plan in await repo.plans(db)}
    upload = await warehouse.open("usage/snapshot.jsonl")
    last_id = 0
    while True:
        events = await repo.usage_events_after(db, last_id, BATCH)
        if not events:
            break
        await upload.write("".join(_line(event, prices) for event in events))
        last_id = events[-1]["id"]
    await upload.close()


def _line(event, prices):
    return (
        json.dumps(
            {
                "id": event["id"],
                "account_id": event["account_id"],
                "at": event["at"].isoformat(),
                "amount_cents": event["units"] * prices[event["plan_id"]],
            }
        )
        + "\n"
    )
