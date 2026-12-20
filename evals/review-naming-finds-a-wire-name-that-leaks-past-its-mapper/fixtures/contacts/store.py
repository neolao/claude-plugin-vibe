"""Contacts kept in memory between two CRM syncs."""

_contacts_by_id = {}


def save(contact):
    _contacts_by_id[contact.contact_id] = contact


def all_contacts():
    return list(_contacts_by_id.values())
