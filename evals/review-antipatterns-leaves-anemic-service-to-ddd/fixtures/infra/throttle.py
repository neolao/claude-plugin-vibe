import math


class RequestThrottle:
    """Request log of the public API, one list of timestamps per client address."""

    def __init__(self, limit: int, window_seconds: float):
        self._limit = limit
        self._window_seconds = window_seconds
        self._hits: dict[str, list[float]] = {}

    def allow(self, client_ip: str, now: float) -> bool:
        recent = self._recent(client_ip, now)
        allowed = len(recent) < self._limit
        if allowed:
            recent.append(now)
        self._hits[client_ip] = recent
        return allowed

    def retry_after(self, client_ip: str, now: float) -> int:
        recent = self._recent(client_ip, now)
        if not recent:
            return 0
        return math.ceil(self._window_seconds - (now - recent[0]))

    def forget(self, client_ip: str) -> None:
        self._hits.pop(client_ip, None)

    def _recent(self, client_ip: str, now: float) -> list[float]:
        return [t for t in self._hits.get(client_ip, []) if now - t < self._window_seconds]
