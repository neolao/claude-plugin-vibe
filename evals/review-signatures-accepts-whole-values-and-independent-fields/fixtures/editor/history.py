class SelectionHistory:
    """Undo stack of the selection. `remember` is called before each change, `restore` on undo."""

    def __init__(self):
        self._saved = []

    def remember(self, selection):
        self._saved.append(selection)

    def restore(self, current):
        if not self._saved:
            return current
        return self._saved.pop()
