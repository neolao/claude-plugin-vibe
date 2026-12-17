class HoverState:
    """What the pointer is over. One instance per viewport, refreshed by the picker on every pointer move."""

    def __init__(self):
        self.pointer = (0.0, 0.0)
        self.shape = None
        self.edge_index = -1
        self.point = None
