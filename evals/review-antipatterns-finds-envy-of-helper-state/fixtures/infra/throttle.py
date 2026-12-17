class RequestThrottle:
    """Request log of the public API, one list of timestamps per client address."""

    def __init__(self, limit: int, window_seconds: float):
        self.limit = limit
        self.window_seconds = window_seconds
        self.hits: dict[str, list[float]] = {}

    def forget(self, client_ip: str) -> None:
        self.hits.pop(client_ip, None)
