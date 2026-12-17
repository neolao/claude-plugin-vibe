"""Label layout sent to the warehouse printer; called once per parcel."""
from shipping.carriers import Carrier, require_every_carrier

LABEL_LAYOUTS = {Carrier.POST: "A6", Carrier.COURIER: "10x15", Carrier.PICKUP: "A7"}
require_every_carrier(LABEL_LAYOUTS, "LABEL_LAYOUTS")


def label_layout(carrier):
    return LABEL_LAYOUTS[carrier]
