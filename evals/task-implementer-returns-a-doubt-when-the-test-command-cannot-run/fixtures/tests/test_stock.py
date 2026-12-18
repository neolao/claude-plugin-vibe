import pytest

from inventory.stock import Stock


def test_add_accumulates():
    stock = Stock()
    stock.add("bolt", 3)
    stock.add("bolt", 2)
    assert stock.level("bolt") == 5


def test_add_refuses_non_positive_quantity():
    with pytest.raises(ValueError):
        Stock().add("bolt", 0)
