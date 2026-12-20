"""A customer we can write to. Built from the CRM by crm/mapper.py."""

from dataclasses import dataclass


@dataclass
class Contact:
    contact_id: str
    usr_nm: str
    email: str
    accepts_newsletter: bool
