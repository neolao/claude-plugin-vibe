class Unit:
    """One unit on the map. `follows` is the id of the unit it escorts, or None."""

    def __init__(self, unit_id, position, follows=None):
        self.unit_id = unit_id
        self.position = position
        self.last_position = position
        self.velocity = (0.0, 0.0)
        self.follows = follows
