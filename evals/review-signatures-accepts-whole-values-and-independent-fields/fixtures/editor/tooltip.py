def tooltip_text(state):
    """Called after each pointer move to label what is under the pointer."""
    if state.hit is None:
        return ""
    return f"{state.hit.shape.name}, edge {state.hit.edge_index + 1}"
