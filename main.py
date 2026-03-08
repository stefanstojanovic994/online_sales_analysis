from product import Product
from product_manager import ProductManager
from cart import Cart

manager = ProductManager()

product1 = Product("Gaming Laptop", 1500, 3)
product2 = Product("Wireless Mouse", 30, 15)
product3 = Product("Mechanical Keyboard", 80, 8)
product4 = Product("Monitor", 300, 7)

manager.add_product(product1)
manager.add_product(product2)
manager.add_product(product3)
manager.add_product(product4)

cart = Cart()
cart.add_to_cart(manager.products[0])
cart.add_to_cart(manager.products[1])
cart.add_to_cart(manager.products[2])

cart.show_cart()
print(f"Ukupna vrednost za naplatu: {cart.calculate_total()}")