import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from parcel_tracker.store import ParcelStore

STORE = ParcelStore()


class ParcelHandler(BaseHTTPRequestHandler):
    """Serves GET /parcels/<id> to the customer-facing tracking page."""

    def do_GET(self) -> None:
        prefix = "/parcels/"
        if not self.path.startswith(prefix):
            self._reply(404, {"error": "not found"})
            return
        status = STORE.status_of(self.path[len(prefix):])
        if status is None:
            self._reply(404, {"error": "unknown parcel"})
            return
        self._reply(200, {"status": status})

    def _reply(self, code: int, body: dict[str, str]) -> None:
        payload = json.dumps(body).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


def main() -> None:
    ThreadingHTTPServer(("127.0.0.1", 8080), ParcelHandler).serve_forever()


if __name__ == "__main__":
    main()
