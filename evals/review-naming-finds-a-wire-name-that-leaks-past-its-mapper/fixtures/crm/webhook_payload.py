"""Body of the CRM's contact.updated webhook, field for field. Parsed by crm/endpoint.py."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ContactUpdatedPayload:
    usr_id: str
    usr_nm: str
    eml_addr: str
    opt_in_flg: bool


def parse(body):
    return ContactUpdatedPayload(
        usr_id=body["usr_id"],
        usr_nm=body["usr_nm"],
        eml_addr=body["eml_addr"],
        opt_in_flg=body["opt_in_flg"],
    )
