class ParcelStore:
    """Holds the last known status of each parcel; filled by the carrier feed."""

    def __init__(self) -> None:
        self._statuses: dict[str, str] = {}

    def record(self, parcel_id: str, status: str) -> None:
        self._statuses[parcel_id] = status

    def status_of(self, parcel_id: str) -> str | None:
        return self._statuses.get(parcel_id)
