REACH = 6.0


class Shape:
    def __init__(self, name, outline, hidden=False):
        self.name = name
        self.outline = outline
        self.hidden = hidden


class Hit:
    """Result of a hit test: the shape, its nearest edge and the closest point on that edge."""

    def __init__(self, shape, edge_index, point):
        self.shape = shape
        self.edge_index = edge_index
        self.point = point


def closest_point(start, end, pointer):
    dx = end[0] - start[0]
    dy = end[1] - start[1]
    length_squared = dx * dx + dy * dy
    if length_squared == 0:
        return start
    ratio = ((pointer[0] - start[0]) * dx + (pointer[1] - start[1]) * dy) / length_squared
    ratio = max(0.0, min(1.0, ratio))
    return (start[0] + ratio * dx, start[1] + ratio * dy)


def distance(a, b):
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5


class Scene:
    def __init__(self, shapes):
        self.shapes = shapes

    def hit_test(self, pointer, include_hidden):
        """Return the Hit of the topmost shape within reach of the pointer, or None.

        The outliner panel passes include_hidden=True: it highlights hidden shapes too.
        """
        for shape in reversed(self.shapes):
            if shape.hidden and not include_hidden:
                continue
            corners = shape.outline
            for index in range(len(corners)):
                start = corners[index]
                end = corners[(index + 1) % len(corners)]
                point = closest_point(start, end, pointer)
                if distance(point, pointer) <= REACH:
                    return Hit(shape, index, point)
        return None
