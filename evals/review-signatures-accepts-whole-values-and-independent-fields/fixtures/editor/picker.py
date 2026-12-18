def update_hover(state, scene, pointer):
    """Called on every pointer move, before the tooltip and the snapping read the state."""
    state.pointer = pointer
    state.hit = scene.hit_test(pointer, include_hidden=False)
