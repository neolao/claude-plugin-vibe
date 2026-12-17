import os

SMTP_HOST = os.environ.get("SMTP_HOST", "localhost")
SMTP_PORT = int(os.environ.get("SMTP_PORT", "25"))
SENDER = os.environ.get("SENDER", "statements@example.org")
POST_API_URL = os.environ.get("POST_API_URL", "http://localhost:8025")
FAX_ENABLED = False
