"""Pagination of the product listing. Called from the catalogue page."""


def proc(items, number, size):
    start = number * size
    return items[start:start + size - 1]
