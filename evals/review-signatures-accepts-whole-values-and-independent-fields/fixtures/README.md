# outline-desk

Small 2D outline editor. `editor/scene.py` holds the shapes and the hit
test, `editor/picker.py` refreshes what the pointer is over on every move,
`editor/tooltip.py` and `editor/snapping.py` read it, `editor/selection.py`
and `editor/history.py` carry the selection and its undo stack,
`editor/session.py` says who is editing which document. No test suite yet.
