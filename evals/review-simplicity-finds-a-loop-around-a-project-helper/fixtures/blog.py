from text_utils import slugify


def tag_urls(post):
    """Called when a post is published, to link each of its tags."""
    urls = []
    for tag in post["tags"]:
        urls.append(f"/tags/{slugify(tag)}")
    return urls
