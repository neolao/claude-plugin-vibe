"""HTTP endpoint the CRM posts its contact.updated webhook to."""

import json
from http.server import BaseHTTPRequestHandler

from contacts.store import save
from crm.mapper import to_contact
from crm.webhook_payload import parse


class CrmWebhookEndpoint(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers["Content-Length"])
        body = json.loads(self.rfile.read(length))
        save(to_contact(parse(body)))
        self.send_response(204)
        self.end_headers()
