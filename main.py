from product import Product
from product_manager import ProductManager
from cart import Cart

manager = ProductManager()

product1 = Product("Laptop", 1200, 5)
product2 = Product("Mouse", 25, 20)
product3 = Product("Keyboard", 50, 10)
product4 = Product("Monitor", 300, 7)

manager.add_product(product1)
manager.add_product(product2)
manager.add_product(product3)
manager.add_product(product4)

print("Dostupni proizvodi:")
manager.show_all_products()

print(f"Ukupna vrednost inventara: {manager.total_inventory_value()}")

cart = Cart()
cart.add_to_cart(manager.products[0])
cart.add_to_cart(manager.products[1])
cart.add_to_cart(manager.products[2])

cart.show_cart()
print(f"Ukupna vrednost za naplatu: {cart.calculate_total()}")