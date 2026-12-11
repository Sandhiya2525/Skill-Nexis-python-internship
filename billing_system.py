
class Product:

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def calculate_total(self):
        return self.price * self.quantity


class Bill:

    def __init__(self):
        self.products = []
        self.tax_rate = 0.05

    def add_product(self, product):
        self.products.append(product)

    def calculate_total(self):
        total = 0
        for product in self.products:
            total += product.calculate_total()
        return total

    def calculate_tax(self):
        return self.calculate_total() * self.tax_rate

    def display_bill(self):
        print("\n--------------- BILL ---------------")
        print(f"{'Product':<15}{'Price':<10}{'Qty':<8}{'Total'}")
        print("------------------------------------")

        for product in self.products:
            print(f"{product.name:<15}{product.price:<10.2f}"
                  f"{product.quantity:<8}{product.calculate_total():.2f}")

        subtotal = self.calculate_total()
        tax = self.calculate_tax()
        final_total = subtotal + tax

        print("------------------------------------")
        print("Subtotal:", subtotal)
        print("Tax (5%):", tax)
        print("Final Amount:", final_total)
        print("------------------------------------")


# Create products
p1 = Product("Pen", 10, 5)
p2 = Product("Notebook", 50, 3)
p3 = Product("Pencil", 5, 4)

# Create bill
bill = Bill()

# Add products to bill
bill.add_product(p1)
bill.add_product(p2)
bill.add_product(p3)

# Display final bill
bill.display_bill()
