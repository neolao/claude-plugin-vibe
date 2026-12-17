from ledger import jobs


def register(scheduler, db, warehouse):
    scheduler.cron("0 3 * * *", jobs.nightly_snapshot, db, warehouse)
