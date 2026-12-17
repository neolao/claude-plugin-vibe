import os
import time


class Session:
    """Who is editing which document since when. Shown in the title bar and written to the autosave header."""

    def __init__(self, user, document_path, opened_at):
        self.user = user
        self.document_path = document_path
        self.opened_at = opened_at


def open_session(arguments):
    """Called once at startup with the parsed command line."""
    return Session(os.environ.get("USER", "unknown"), arguments.document, time.time())
