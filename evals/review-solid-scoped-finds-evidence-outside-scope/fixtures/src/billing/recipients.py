from dataclasses import dataclass


@dataclass
class Recipient:
    id: int
    name: str
    email: str
    phone: str
    address: str
    vat_number: str
    created_at: str
    credit_limit_cents: int
