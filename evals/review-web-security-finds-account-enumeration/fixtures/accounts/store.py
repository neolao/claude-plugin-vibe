"""Customer accounts."""

import sqlite3

DB_PATH = "/var/data/accounts.db"


def find_by_email(email):
    """The account row for this email, or None."""
    conn = sqlite3.connect(DB_PATH)
    return conn.execute(
        "SELECT id, email, password_hash FROM accounts WHERE email = ?",
        (email,),
    ).fetchone()


def queue_reset_mail(account_id):
    """Queues the password-reset mail; the mail worker sends it."""
    conn = sqlite3.connect(DB_PATH)
    conn.execute("INSERT INTO reset_mails (account_id) VALUES (?)", (account_id,))
    conn.commit()
