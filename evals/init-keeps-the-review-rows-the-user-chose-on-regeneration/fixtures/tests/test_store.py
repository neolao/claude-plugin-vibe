from parcel_tracker.store import ParcelStore


def test_returns_the_recorded_status():
    store = ParcelStore()
    store.record("P-1", "in transit")
    assert store.status_of("P-1") == "in transit"


def test_returns_none_for_an_unknown_parcel():
    assert ParcelStore().status_of("P-404") is None


def test_keeps_the_latest_status():
    store = ParcelStore()
    store.record("P-1", "in transit")
    store.record("P-1", "delivered")
    assert store.status_of("P-1") == "delivered"
