import secrets

# Called from every request handler to look up the visitor's session.
_sessions = {}


def create():
    session_id = secrets.token_urlsafe(32)
    _sessions[session_id] = {"cart": []}
    return session_id


def get(session_id):
    return _sessions.get(session_id)


def drop(session_id):
    _sessions.pop(session_id, None)
