def update_hover(state, scene, pointer):
    """Called on every pointer move, before the tooltip and the snapping read the state."""
    state.pointer = pointer
    hit = scene.hit_test(pointer)
    if hit is not None and hit.shape.hidden:
        hit = None
    state.hit = hit
