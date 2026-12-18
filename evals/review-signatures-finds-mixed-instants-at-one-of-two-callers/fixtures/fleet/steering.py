def steer(position, target, dt, speed_limit):
    """Velocity that brings a unit from `position` to `target` within one frame, capped to `speed_limit`."""
    dx = target[0] - position[0]
    dy = target[1] - position[1]
    distance = (dx * dx + dy * dy) ** 0.5
    if distance == 0:
        return (0.0, 0.0)
    speed = min(speed_limit, distance / dt)
    return (dx / distance * speed, dy / distance * speed)
