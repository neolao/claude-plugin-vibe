from abc import ABC, abstractmethod


class PricingStrategy(ABC):
    @abstractmethod
    def price(self, item):
        ...


class ListPricing(PricingStrategy):
    def price(self, item):
        return item.list_price
