class Selection:
    """The selected shapes and how they are being transformed. One instance per document."""

    def __init__(self):
        self.shapes = []
        self.pivot = (0.0, 0.0)
        self.angle = 0.0
        self.locked = False

    def assign(self, other):
        self.shapes = list(other.shapes)
        self.pivot = other.pivot
        self.angle = other.angle

    def clear(self):
        self.shapes = []
        self.pivot = (0.0, 0.0)
        self.angle = 0.0
        self.locked = False
