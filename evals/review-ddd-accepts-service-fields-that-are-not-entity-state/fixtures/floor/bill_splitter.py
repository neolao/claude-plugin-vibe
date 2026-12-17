from floor.tab import Bill


# Called when a party asks to pay separately.
class BillSplitter:
    def __init__(self):
        self._shares: dict[str, int] = {}

    def split(self, bill: Bill, guests: list[str]) -> dict[str, int]:
        self._shares = {}
        even_share = bill.total_cents // len(guests)
        for guest in guests:
            self._add(guest, even_share)
        # The cents an even split leaves over go to the guest who asked.
        self._add(guests[0], bill.total_cents - even_share * len(guests))
        return dict(self._shares)

    def _add(self, guest: str, cents: int) -> None:
        self._shares[guest] = self._shares.get(guest, 0) + cents
