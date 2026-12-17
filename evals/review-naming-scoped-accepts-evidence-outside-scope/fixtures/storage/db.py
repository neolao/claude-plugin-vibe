"""Access to the rows of the application database."""

_TABLES = {}


def row(table, key):
    return _TABLES[table][key]


def rows(table):
    return list(_TABLES[table].values())
