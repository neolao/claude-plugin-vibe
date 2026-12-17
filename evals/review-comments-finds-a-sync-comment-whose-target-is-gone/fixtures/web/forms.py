"""Upload form; called from the upload view."""
from storage.limits import ALLOWED_TYPES, MAX_UPLOAD_MB


def validate(upload):
    if upload.content_type not in ALLOWED_TYPES:
        return "unsupported type"
    if upload.size > MAX_UPLOAD_MB * 1024 * 1024:
        return f"file larger than {MAX_UPLOAD_MB} MB"
    return None
