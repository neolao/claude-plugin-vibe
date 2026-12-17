import os

SMTP_HOST = os.environ.get("SMTP_HOST", "localhost")
SMTP_PORT = int(os.environ.get("SMTP_PORT", "25"))
SENDER = os.environ.get("SENDER", "statements@example.org")
POST_API_URL = os.environ.get("POST_API_URL", "http://localhost:8025")
FAX_ENABLED = os.environ.get("FAX_ENABLED") == "1"
FAX_API_URL = os.environ.get("FAX_API_URL", "http://localhost:8026")
ARCHIVE_BUCKET = os.environ.get("ARCHIVE_BUCKET", "letters")
ARCHIVE_REGION = os.environ.get("ARCHIVE_REGION", "eu-west-1")
ARCHIVE_RETENTION_DAYS = 365
