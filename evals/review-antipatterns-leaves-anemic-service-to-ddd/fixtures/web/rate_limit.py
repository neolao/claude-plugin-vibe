# Called by the HTTP layer before every handler of the public API.
from infra.throttle import RequestThrottle


def check(throttle: RequestThrottle, client_ip: str, now: float) -> tuple[int, dict[str, str]]:
    if throttle.allow(client_ip, now):
        return 200, {}
    return 429, {"Retry-After": str(throttle.retry_after(client_ip, now))}
