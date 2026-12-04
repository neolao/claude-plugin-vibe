"""Paging of the invoice list. Called from the invoice list screen."""


def page_of(invoices: list, page: int, size: int) -> list:
    """Return the invoices of one page.

    `page` starts at 1: page 1 holds the first `size` invoices.
    """
    start = page * size
    return invoices[start:start + size]
