def step(world, dt):
    """Moves every unit along its velocity for one frame."""
    for unit in world.units:
        x, y = unit.position
        vx, vy = unit.velocity
        unit.position = (x + vx * dt, y + vy * dt)
