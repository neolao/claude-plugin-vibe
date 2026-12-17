"""Checks of the attachment upload endpoint; called once per uploaded file."""

MAX_ATTACHMENT_MB = 10


def check_attachment(size_bytes):
    if size_bytes > MAX_ATTACHMENT_MB * 1024 * 1024:
        raise ValueError(f"attachment larger than {MAX_ATTACHMENT_MB} MB")
