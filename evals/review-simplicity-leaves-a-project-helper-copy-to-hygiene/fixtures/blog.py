import re


def post_url(post):
    """Called when a post is published."""
    title = post["title"].strip().lower()
    segment = re.sub(r"[^a-z0-9]+", "-", title)
    segment = segment.strip("-")
    return f"/blog/{segment}"
