# Called by the HTTP layer before every handler of the public API.
import math

from infra.throttle import RequestThrottle


def check(throttle: RequestThrottle, client_ip: str, now: float) -> tuple[int, dict[str, str]]:
    recent = [t for t in throttle.hits.get(client_ip, []) if now - t < throttle.window_seconds]
    if len(recent) >= throttle.limit:
        throttle.hits[client_ip] = recent
        wait = throttle.window_seconds - (now - recent[0])
        return 429, {"Retry-After": str(math.ceil(wait))}
    recent.append(now)
    throttle.hits[client_ip] = recent
    return 200, {}
