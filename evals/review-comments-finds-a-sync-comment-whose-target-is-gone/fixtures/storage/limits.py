"""Upload limits, read by the upload form and the storage checks."""

MAX_UPLOAD_MB = 25  # keep in sync with UPLOAD_LIMIT_MB in web/static/upload.js
ALLOWED_TYPES = ("image/png", "image/jpeg", "application/pdf")
