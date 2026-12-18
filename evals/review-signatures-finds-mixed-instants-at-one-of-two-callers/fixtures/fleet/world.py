from fleet import physics
from fleet.steering import steer


class World:
    def __init__(self, units, speed_limit):
        self.units = units
        self.speed_limit = speed_limit
        self._by_id = {unit.unit_id: unit for unit in units}

    def target_of(self, unit):
        """Where an escorting unit heads: the current position of the unit it follows."""
        return self._by_id[unit.follows].position

    def tick(self, dt):
        """Called once per frame by the game loop."""
        for unit in self.units:
            unit.last_position = unit.position
        physics.step(self, dt)
        for unit in self.units:
            if unit.follows is not None:
                unit.velocity = steer(unit.last_position, self.target_of(unit), dt, self.speed_limit)
