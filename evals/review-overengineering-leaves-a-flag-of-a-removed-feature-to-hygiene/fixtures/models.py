from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Customer:
    email: str
    postal_address: Optional[str] = None
    fax_number: Optional[str] = None


@dataclass(frozen=True)
class Letter:
    subject: str
    body: str
