from dataclasses import dataclass


@dataclass(frozen=True)
class Selection:
    """The selected shapes and how they are being transformed. Replaced as a whole on each change."""

    shapes: tuple = ()
    pivot: tuple = (0.0, 0.0)
    angle: float = 0.0
    locked: bool = False
