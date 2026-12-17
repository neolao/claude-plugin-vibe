from editor.selection import Selection


class SelectionHistory:
    """Undo stack of the selection. `remember` is called before each change, `restore` on undo."""

    def __init__(self):
        self._saved = []

    def remember(self, selection):
        saved = Selection()
        saved.assign(selection)
        self._saved.append(saved)

    def restore(self, selection):
        if not self._saved:
            return
        selection.assign(self._saved.pop())
