"""Turns the CRM webhook body into our Contact."""

from contacts.contact import Contact


def to_contact(payload):
    return Contact(
        contact_id=payload.usr_id,
        usr_nm=payload.usr_nm,
        email=payload.eml_addr,
        accepts_newsletter=payload.opt_in_flg,
    )
