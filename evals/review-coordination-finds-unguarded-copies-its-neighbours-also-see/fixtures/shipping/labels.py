"""Label layout sent to the warehouse printer; called once per parcel."""


def label_layout(carrier):
    if carrier == "post":
        return "A6"
    if carrier == "courier":
        return "10x15"
    if carrier == "pickup":
        return "A7"
    return "A6"
