from flask import Flask, jsonify, request

from app import sessions

app = Flask(__name__)


@app.post("/session")
def open_session():
    return jsonify({"session": sessions.create()})


@app.post("/cart")
def add_to_cart():
    session = sessions.get(request.headers.get("X-Session", ""))
    if session is None:
        return jsonify({"error": "unknown session"}), 401
    session["cart"].append(request.get_json()["sku"])
    return jsonify({"cart": session["cart"]})
