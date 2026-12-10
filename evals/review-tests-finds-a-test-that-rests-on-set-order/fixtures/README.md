# ticket-tags

Rules the module implements:

- `tags.unique_tags(tickets)`: every tag used by at least one ticket, each
  once. The support dashboard shows them as filter chips.
- `tags.tags_in_display_order(tickets)`: the same tags, alphabetically, for
  the export header.
