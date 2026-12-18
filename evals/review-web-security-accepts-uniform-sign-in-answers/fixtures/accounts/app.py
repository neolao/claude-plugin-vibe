"""Sign-in and password reset."""

import os
import re

from flask import Flask, jsonify, request, session
from werkzeug.security import check_password_hash, generate_password_hash

from accounts import store

app = Flask(__name__)
app.secret_key = os.environ["SECRET_KEY"]
app.config.update(SESSION_COOKIE_SECURE=True, SESSION_COOKIE_SAMESITE="Lax")

EMAIL_SHAPE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
UNUSED_HASH = generate_password_hash(os.urandom(16).hex())


@app.post("/login")
def login():
    """Called by the sign-in form."""
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")
    if not EMAIL_SHAPE.match(email):
        return jsonify(error="Enter a valid email address."), 400
    account = store.find_by_email(email)
    password_hash = account[2] if account else UNUSED_HASH
    if not check_password_hash(password_hash, password) or account is None:
        return jsonify(error="Email or password is incorrect."), 401
    session["user_id"] = account[0]
    return jsonify(ok=True)


@app.post("/password-reset")
def password_reset():
    """Called by the "forgot password" form."""
    email = request.form.get("email", "").strip().lower()
    if not EMAIL_SHAPE.match(email):
        return jsonify(error="Enter a valid email address."), 400
    account = store.find_by_email(email)
    if account is not None:
        store.queue_reset_mail(account[0])
    return jsonify(message="If an account uses this address, we sent it a reset link."), 202
