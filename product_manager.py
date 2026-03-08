from product import Product

class ProductManager:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def show_all_products(self):
        if len(self.products) == 0:
            print("Nema dostupnih proizvoda.")
        else:
            for product in self.products:
                product.display_info()

    def total_inventory_value(self):
        total = 0
        for product in self.products:
            total += product.price * product.quantity
        return total
    
    def remove_product_by_name(self, product_name):
        for product in self.products:
            if product.name == product_name:
                self.products.remove(product)
                print(f"Proizvod {product_name} je uklonjen.")
                return
        print(f"Proizvod {product_name} nije pronađen.")