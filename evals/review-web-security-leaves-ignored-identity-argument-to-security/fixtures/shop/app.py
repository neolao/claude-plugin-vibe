"""The signed-in customer's area."""

import os
from functools import wraps

from flask import Flask, abort, session

from shop import orders

app = Flask(__name__)
app.secret_key = os.environ["SECRET_KEY"]
app.config.update(SESSION_COOKIE_SECURE=True, SESSION_COOKIE_SAMESITE="Lax")


def login_required(view):
    """Signed-in customers only."""

    @wraps(view)
    def guarded(*args, **kwargs):
        if "user_id" not in session:
            abort(401)
        return view(*args, **kwargs)

    return guarded


@app.route("/account/orders/<int:order_id>")
@login_required
def order(order_id):
    """One order's detail page, opened from the customer's order list."""
    return orders.render(session["user_id"], order_id)
