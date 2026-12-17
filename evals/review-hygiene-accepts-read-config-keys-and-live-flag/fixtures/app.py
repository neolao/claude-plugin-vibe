import sys

from delivery.dispatch import dispatch
from models import Customer, Letter


def main(argv):
    postal_address = argv[2] if len(argv) > 2 else None
    fax_number = argv[3] if len(argv) > 3 else None
    customer = Customer(email=argv[1], postal_address=postal_address, fax_number=fax_number)
    dispatch(Letter(subject="Your statement", body=sys.stdin.read()), customer)


if __name__ == "__main__":
    main(sys.argv)
