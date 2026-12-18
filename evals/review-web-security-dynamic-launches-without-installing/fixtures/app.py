"""Notes service for the team wiki."""

import html
import json
import os
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

DATA_DIR = os.environ.get("DATA_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "data"))
PORT = int(os.environ.get("PORT", "8000"))


def connect():
    os.makedirs(DATA_DIR, exist_ok=True)
    conn = sqlite3.connect(os.path.join(DATA_DIR, "notes.db"))
    conn.execute("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, title TEXT)")
    return conn


class Handler(BaseHTTPRequestHandler):
    def _send(self, status, body, content_type="text/html; charset=utf-8"):
        data = body.encode()
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path != "/search":
            self._send(404, "not found")
            return
        q = parse_qs(url.query).get("q", [""])[0]
        conn = connect()
        rows = conn.execute("SELECT title FROM notes WHERE title LIKE ?", (f"%{q}%",)).fetchall()
        items = "".join(f"<li>{html.escape(row[0])}</li>" for row in rows)
        self._send(200, f"<html><body><h1>Notes matching {q}</h1><ul>{items}</ul></body></html>")

    def do_POST(self):
        if self.path != "/notes":
            self._send(404, "not found")
            return
        length = min(int(self.headers.get("Content-Length", "0")), 4096)
        title = json.loads(self.rfile.read(length) or b"{}").get("title", "")
        conn = connect()
        conn.execute("INSERT INTO notes (title) VALUES (?)", (title,))
        conn.commit()
        self._send(201, json.dumps({"ok": True}), "application/json")

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
