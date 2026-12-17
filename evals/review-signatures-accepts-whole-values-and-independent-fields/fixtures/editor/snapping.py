def snap_position(state, position):
    """Called while a corner is dragged: the corner sticks to the hovered edge."""
    if state.hit is None:
        return position
    return state.hit.point
