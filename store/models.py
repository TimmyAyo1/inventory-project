from abc import ABC, abstractmethod
class Product(ABC):
    def __init__(self, name, price):
        self._name = name
        self._price = price

    @abstractmethod
    def get_total_price(self, quantity):
        pass

    def display_info(self):
        print(f"Product: {self._name}, | Base Price: ${self._price}")


class PhysicalProduct(Product):
    def __init__(self, name, price, weight):
        super().__init__(name, price)
        self._weight = weight
    def get_total_price(self, quantity):
        shipping_fee = self._weight * 5
        total_price = (self._price * quantity) + shipping_fee
        return total_price
    

class DigitalProduct(Product):
    def __init__(self, name, price, download_link):
        super().__init__(name, price)
        self._download_link = download_link
    def get_total_price(self, quantity):
        total_price = self._price * quantity
        return total_price