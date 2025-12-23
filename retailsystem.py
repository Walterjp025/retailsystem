# Retail Shop Management System
# Walter Nyagiro 
# ABMI/00945/2023


# ----- Classes -----
class Product:
    def __init__(self, pid, name, price):
        self.pid = pid
        self.name = name
        self.price = price

    def get_price(self):
        return self.price


class DiscountedProduct(Product):
    def __init__(self, pid, name, price, discount):
        super().__init__(pid, name, price)
        self.discount = discount  # percentage

    def get_price(self):  # Polymorphism
        return self.price - (self.price * self.discount / 100)


class Payment:
    def pay(self, amount):
        pass


class CardPayment(Payment):
    def pay(self, amount):
        print(f"Paid KES {amount} using Card.")


class MpesaPayment(Payment):
    def pay(self, amount):
        print(f"Paid KES {amount} using M-Pesa.")


# ----- Data Structure -----
products = []
cart = []


# ----- Functions -----
def add_product():
    pid = input("Enter product ID: ")
    name = input("Enter product name: ")
    price = float(input("Enter price: "))
    discount = float(input("Enter discount (0 if none): "))

    if discount > 0:
        products.append(DiscountedProduct(pid, name, price, discount))
    else:
        products.append(Product(pid, name, price))

    print("Product added successfully.\n")


def view_products():
    if not products:
        print("No products available.\n")
        return

    for p in products:
        print(f"ID:{p.pid} Name:{p.name} Price:{p.get_price()}")
    print()


def search_product():
    pid = input("Enter product ID to search: ")
    for p in products:
        if p.pid == pid:
            print(f"Found: {p.name} - Price {p.get_price()}\n")
            return
    print("Product not found.\n")


def update_product():
    pid = input("Enter product ID to update: ")
    for p in products:
        if p.pid == pid:
            new_price = float(input("Enter new price: "))
            p.price = new_price
            print("Product updated.\n")
            return
    print("Product not found.\n")


def select_products():
    cart.clear()
    while True:
        pid = input("Enter product ID to add to cart (or 0 to stop): ")
        if pid == "0":
            break
        for p in products:
            if p.pid == pid:
                cart.append(p)
                print("Added to cart.")
                break
        else:
            print("Product not found.")
    print()


def checkout():
    if not cart:
        print("Cart is empty.\n")
        return

    total = 0
    print("\nSelected Products:")
    for p in cart:
        print(f"{p.name} - {p.get_price()}")
        total += p.get_price()

    print(f"Total Amount: KES {total}")

    choice = input("Payment method (1.Card 2.Mpesa): ")
    payment = CardPayment() if choice == "1" else MpesaPayment()
    payment.pay(total)
    print("Checkout successful.\n")


# ----- Menu -----
def menu():
    while True:
        print("=== RETAIL SHOP MENU ===")
        print("1. Add new product")
        print("2. View all products")
        print("3. Search product by ID")
        print("4. Update product price")
        print("5. Select products & Checkout")
        print("6. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_product()
        elif choice == "2":
            view_products()
        elif choice == "3":
            search_product()
        elif choice == "4":
            update_product()
        elif choice == "5":
            select_products()
            checkout()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.\n")


# ----- Run Program -----
menu()