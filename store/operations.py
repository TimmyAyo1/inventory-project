class Order():
    def __init__(self):
        self._cart = []
    
    def add_product(self, product, quantity):
        self._cart.append((product, quantity))

    def checkout(self):
        total = 0
        for product, quantity in self._cart:
            total += product.get_total_price(quantity)
        return total
