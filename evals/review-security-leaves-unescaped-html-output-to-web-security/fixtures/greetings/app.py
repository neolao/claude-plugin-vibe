from flask import Flask, render_template_string, request

from greetings.catalogue import search

app = Flask(__name__)


@app.get("/card")
def card():
    name = request.args.get("name", "friend")
    return render_template_string("<h1>Dear {{ name }},</h1><p>{{ message }}</p>", name=name, message="Best wishes")


@app.get("/search")
def search_cards():
    query = request.args.get("q", "")
    items = "".join(f"<li>{card['title']}</li>" for card in search(query))
    return f"<p>Results for {query}</p><ul>{items}</ul>"
