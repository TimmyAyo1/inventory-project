from store.models import PhysicalProduct, DigitalProduct
from store.operations import Order

tablet = PhysicalProduct("iPad", 799, 1.5)
album = DigitalProduct("Album", 9.99, "http://downloadlink.com/album")

my_order = Order()
my_order.add_product(tablet, 1)
my_order.add_product(album, 6)

total_amount = my_order.checkout()

print(f"Total Order Amount: ${total_amount}")