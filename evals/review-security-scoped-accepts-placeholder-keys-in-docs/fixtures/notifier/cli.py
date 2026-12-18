import subprocess
import sys

from notifier import mail
from notifier.orders import load_order


def resend(order_id):
    order = load_order(order_id)
    mail.send(order["email"], f"Your order {order_id}", order["confirmation"])


def print_invoice(invoice_file):
    subprocess.run(f"lpr -P backoffice {invoice_file}", shell=True, check=True)


if __name__ == "__main__":
    command, argument = sys.argv[1], sys.argv[2]
    if command == "resend":
        resend(argument)
    elif command == "print":
        print_invoice(argument)
