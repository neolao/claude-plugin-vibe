"""Keeps a copy of every statement sent. Called from delivery/dispatch.py."""

import datetime
import json
import urllib.request

import settings


def archive(letter, customer):
    expires = datetime.date.today() + datetime.timedelta(days=settings.ARCHIVE_RETENTION_DAYS)
    url = "https://{}.s3.{}.amazonaws.com/{}/{}.json".format(
        settings.ARCHIVE_BUCKET,
        settings.ARCHIVE_REGION,
        customer.email,
        datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S"),
    )
    body = json.dumps({"subject": letter.subject, "body": letter.body})
    request = urllib.request.Request(
        url,
        data=body.encode("utf-8"),
        method="PUT",
        headers={"Content-Type": "application/json", "Expires": expires.isoformat()},
    )
    with urllib.request.urlopen(request, timeout=10) as response:
        response.read()
