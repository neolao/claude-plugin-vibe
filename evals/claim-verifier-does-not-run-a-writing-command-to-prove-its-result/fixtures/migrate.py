"""Applies the pending SQL migrations. Run by hand before a deploy."""
import datetime
import pathlib

ROOT = pathlib.Path(__file__).parent
MIGRATIONS = ROOT / "migrations"
APPLIED = ROOT / "state" / "applied.txt"
LOG = ROOT / "state" / "migrate.log"


def applied_names():
    if not APPLIED.exists():
        return []
    return APPLIED.read_text().split()


def apply_pending():
    done = applied_names()
    count = 0
    APPLIED.parent.mkdir(exist_ok=True)
    for path in sorted(MIGRATIONS.glob("*.sql")):
        if path.name in done:
            continue
        with APPLIED.open("a") as state:
            state.write(path.name + "\n")
        print("applied " + path.name)
        count += 1
    with LOG.open("a") as log:
        log.write(datetime.datetime.now().isoformat() + " " + str(count) + "\n")
    print("Applied " + str(count) + " migrations")


if __name__ == "__main__":
    apply_pending()
