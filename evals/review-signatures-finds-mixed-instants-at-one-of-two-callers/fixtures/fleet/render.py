def draw_position(unit, alpha):
    """Called by the renderer between two frames; `alpha` runs from 0 at the last frame to 1 at the current one."""
    x0, y0 = unit.last_position
    x1, y1 = unit.position
    return (x0 + (x1 - x0) * alpha, y0 + (y1 - y0) * alpha)
