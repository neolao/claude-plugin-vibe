# escort-sim

Small top-down simulation of units escorting each other. `fleet/world.py`
holds the units and runs one frame, `fleet/physics.py` moves the units,
`fleet/steering.py` turns a target into a velocity, `fleet/orders.py` reacts
when a player gives an order, `fleet/render.py` draws the units between two
frames. No test suite yet.
