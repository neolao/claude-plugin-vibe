"""Weekly newsletter. Called by the Monday job."""

from contacts.store import all_contacts


def salutation(contact):
    return f"Dear {contact.usr_nm},"


def recipients():
    return [contact for contact in all_contacts() if contact.accepts_newsletter]
