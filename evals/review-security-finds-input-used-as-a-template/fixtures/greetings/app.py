from flask import Flask, render_template, render_template_string, request

from greetings.catalogue import search

app = Flask(__name__)


@app.get("/card")
def card():
    name = request.args.get("name", "friend")
    return render_template_string(f"<h1>Dear {name},</h1><p>{{{{ message }}}}</p>", message="Best wishes")


@app.get("/search")
def search_cards():
    query = request.args.get("q", "")
    return render_template("search.html", query=query, cards=search(query))
