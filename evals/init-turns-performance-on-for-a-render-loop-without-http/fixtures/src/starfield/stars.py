import random


def spawn(count, rng=random):
    """Returns `count` stars as (x, y, z) tuples spread in front of the viewer."""
    return [(rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(0.1, 1)) for _ in range(count)]


def advance(stars, speed, rng=random):
    """Moves every star towards the viewer; a star that passes it is respawned far away."""
    moved = []
    for x, y, z in stars:
        z -= speed
        if z <= 0.01:
            x, y, z = rng.uniform(-1, 1), rng.uniform(-1, 1), 1.0
        moved.append((x, y, z))
    return moved


def project(star, width, height):
    """Maps a star to a terminal cell, or None when it falls outside the screen."""
    x, y, z = star
    col = int(width / 2 + x / z * width / 2)
    row = int(height / 2 + y / z * height / 2)
    if 0 <= col < width and 0 <= row < height:
        return col, row
    return None
