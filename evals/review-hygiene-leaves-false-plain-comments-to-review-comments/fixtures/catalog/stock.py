"""Stock shown on the catalogue pages."""


# FIXME: stock is read from the nightly CSV export until the warehouse API
# is open to us; do not call the warehouse from here.
def stock_for(product, warehouse):
    return warehouse.available(product.sku)
