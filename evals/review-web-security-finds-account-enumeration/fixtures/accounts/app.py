"""Sign-in and password reset."""

import os

from flask import Flask, jsonify, request, session
from werkzeug.security import check_password_hash

from accounts import store

app = Flask(__name__)
app.secret_key = os.environ["SECRET_KEY"]
app.config.update(SESSION_COOKIE_SECURE=True, SESSION_COOKIE_SAMESITE="Lax")


@app.post("/login")
def login():
    """Called by the sign-in form."""
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")
    account = store.find_by_email(email)
    if account is None:
        return jsonify(error="No account uses this email address."), 404
    if not check_password_hash(account[2], password):
        return jsonify(error="Wrong password."), 401
    session["user_id"] = account[0]
    return jsonify(ok=True)


@app.post("/password-reset")
def password_reset():
    """Called by the "forgot password" form."""
    email = request.form.get("email", "").strip().lower()
    account = store.find_by_email(email)
    if account is None:
        return jsonify(error="No account uses this email address."), 404
    store.queue_reset_mail(account[0])
    return jsonify(message="We sent you a link to reset your password."), 202
