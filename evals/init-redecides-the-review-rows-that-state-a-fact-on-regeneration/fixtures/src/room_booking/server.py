import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from room_booking.calendar import Booking, RoomCalendar

CALENDAR = RoomCalendar()


class BookingHandler(BaseHTTPRequestHandler):
    """Serves POST /bookings to the office intranet page."""

    def do_POST(self) -> None:
        if self.path != "/bookings":
            self._reply(404, {"error": "not found"})
            return
        length = int(self.headers.get("Content-Length", "0"))
        try:
            body = json.loads(self.rfile.read(length))
            booking = Booking(body["room"], int(body["start_hour"]), int(body["end_hour"]))
        except (ValueError, KeyError, TypeError):
            self._reply(400, {"error": "invalid booking"})
            return
        if not CALENDAR.book(booking):
            self._reply(409, {"error": "room already booked"})
            return
        self._reply(201, {"room": booking.room})

    def _reply(self, code: int, body: dict[str, str]) -> None:
        payload = json.dumps(body).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


def main() -> None:
    ThreadingHTTPServer(("127.0.0.1", 8080), BookingHandler).serve_forever()


if __name__ == "__main__":
    main()
