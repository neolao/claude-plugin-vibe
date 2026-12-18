from fleet.steering import steer


def order_escort(world, unit, leader, dt):
    """Called between two frames when the player tells `unit` to escort `leader`."""
    unit.follows = leader.unit_id
    unit.velocity = steer(unit.position, world.target_of(unit), dt, world.speed_limit)
