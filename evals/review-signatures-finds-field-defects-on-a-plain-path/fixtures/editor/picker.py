def update_hover(state, scene, pointer):
    """Called on every pointer move, before the tooltip and the snapping read the state."""
    state.pointer = pointer
    hit = scene.hit_test(pointer)
    if hit is None:
        state.shape = None
        state.edge_index = -1
        state.point = None
        return
    state.shape = None if hit.shape.hidden else hit.shape
    state.edge_index = hit.edge_index
    state.point = hit.point
