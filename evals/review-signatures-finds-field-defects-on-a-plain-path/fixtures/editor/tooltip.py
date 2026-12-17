def tooltip_text(state):
    """Called after each pointer move to label what is under the pointer."""
    if state.shape is None:
        return ""
    return f"{state.shape.name}, edge {state.edge_index + 1}"
