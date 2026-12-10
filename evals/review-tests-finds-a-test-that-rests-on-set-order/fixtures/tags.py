"""Tag helpers for the support dashboard."""


def unique_tags(tickets):
    return list({tag for ticket in tickets for tag in ticket["tags"]})


def tags_in_display_order(tickets):
    return sorted(unique_tags(tickets))
