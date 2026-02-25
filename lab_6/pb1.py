"""
Design a simple system that simulates the functionality of an online store.
The store sells various types of products, and users can add them to a shopping cart.
The system must calculate the total amount to be paid, including VAT (value-added tax), and apply discounts when necessary.

Requirements:

    - Create a base class Product with the following attributes and methods:
        name: the name of the product
        price: the base price (without VAT)
        price_with_vat(): returns the price including VAT (use 19% VAT by default)
        __str__(): returns a human-readable description of the product and its price (including VAT)

    - Create a subclass DiscountedProduct that inherits from Product and adds:
        discount: a float between 0 and 1 representing a discount percentage (e.g., 0.2 = 20% discount)
        - Override price_with_vat() to first apply the discount, then add VAT.

    - Create a class ShoppingCart that manages a list of Product objects. It should provide:
        -add_product(product): adds a product to the cart
        -total(): returns the total price (sum of all price_with_vat() values)
        -display(): prints all products and the total to pay.
"""

class Product:
    TVA = 0.19
    def __init__(self, name, price): # constructor
        self.name = name
        self.price = price # pret fara tva
    def price_with_vat(self):
        return self.price * (1+Product.TVA)
    def __str__(self):
        return f"{self.name}: {self.price_with_vat()} RON"

class DiscountedProduct(Product): # clasa care mosteneste Product
    def __init__(self, name, price, discount):
        super().__init__(name, price) # apel constructor din Product
        self.discount = discount
    def price_with_vat(self):
        discounted_price = self.price * (1-self.discount) # reducere
        return discounted_price * (1+Product.TVA) # tva pe pretul redus

class ShoppingCart:
    def __init__(self):
        self.products = []
    def add_product(self, product):
        self.products.append(product) #adaug un produs in cos
    def total(self):
        total = 0
        for product in self.products:
            total += product.price_with_vat()
        return total
    def display(self):
        for product in self.products:
            print(product)
        print(f"Total to pay: {self.total():.2f} RON")


p1 = Product("Pix", 200)
p2 = Product("Creion", 100)
p3 = DiscountedProduct("Tableta", 500, 0.2)  # 20% discount
p4 = DiscountedProduct("Husa de tableta", 250, 0.1)   # 10% discount
cart = ShoppingCart()
cart.add_product(p1)
cart.add_product(p2)
cart.add_product(p3)
cart.add_product(p4)

cart.display()