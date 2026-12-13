#Build the checkout for a small online store. Customers add products to a cart and check out to see what they owe.

#prodcuts which pname and prices
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


#chcekout items with a doctionary for key be the name value be the prices
class Checkout:
    def __init__(self):
        # key: product name, value: {"price": unit price, "quantity": amount in cart}
        self.items = {}

    #method to add items to the cart with inlcudes product and amount which updates the items dictionary as needed
    #make tsure the amount is not negative
    def add_item(self, product, amount):
        if amount < 0:
            raise ValueError("Amount cannot be negative")

        if product.name in self.items:
            self.items[product.name]["quantity"] += amount
        else:
            self.items[product.name] = {"price": product.price, "quantity": amount}

    #method to remove items which has a product and an amount. updates the quantatity
    #make sure amount is not negative
    #make sure the product is in the cart
    def remove_item(self, product, amount):
        if amount < 0:
            raise ValueError("Amount cannot be negative")
        if product.name not in self.items:
            raise KeyError(f"{product.name} is not in the cart")

        self.items[product.name]["quantity"] -= amount
        if self.items[product.name]["quantity"] <= 0:
            del self.items[product.name]

    #method to view all items in cart
    #calculate total price based off of quatanty
    def view_items(self):
        for name, item in self.items.items():
            total = item["price"] * item["quantity"]
            print(f"{name}: {item['quantity']} x ${item['price']:.2f} = ${total:.2f}")

    #method to include discounts. predertine discounts for certain products (Example Aplles 50 % off)jhgjh
    

    #method view total price of items in cart then empty the cart
    #calculate total price based off of quatanty
    def checkout(self):
        total = 0
        for item in self.items.values():
            total += item["price"] * item["quantity"]

        print(f"Total: ${total:.2f}")
        self.items = {}
        return total

#keeps asking until the user types the name of a real product (or "done" if allowed)
def ask_product(products, allow_done):
    while True:
        choice = input("Product name" + (" (or 'done')" if allow_done else "") + ": ").strip().lower()
        if allow_done and choice == "done":
            return None
        if choice in products:
            return products[choice]
        print("That is not a product we sell. Please type one of the names from the list.")


#keeps asking until the user types a whole number greater than 0
def ask_amount():
    while True:
        text = input("Amount: ").strip()
        try:
            amount = int(text)
        except ValueError:
            print("Amount must be a whole number, like 1 or 3.")
            continue
        if amount <= 0:
            print("Amount must be greater than 0.")
            continue
        return amount


#keeps asking until the user types one of the allowed answers
def ask_choice(question, choices):
    while True:
        answer = input(question).strip().lower()
        if answer in choices:
            return answer
        print("Please type " + " or ".join(choices) + ".")


def show_cart(cart):
    print("\nYour cart:")
    if cart.items:
        cart.view_items()
    else:
        print("Your cart is empty.")


if __name__ == "__main__":
    # key: lowercase product name so the user can type it in any case
    products = {
        "apple": Product("Apple", 0.50),
        "bread": Product("Bread", 3.25),
        "milk": Product("Milk", 4.00),
    }
    cart = Checkout()

    #print out to the user to options of products
    print("Products:")
    for product in products.values():
        print(f"{product.name}: ${product.price:.2f}")

    #Have the choose which prodects they want in a loop till they say done
    print("\nChoose the products you want. Type 'done' when you are finished.")
    while True:
        product = ask_product(products, True)
        if product is None:
            break
        cart.add_item(product, ask_amount())

    while True:
        #then print out view_items and ask if they are ready to check out
        show_cart(cart)
        ready = ask_choice("Are you ready to check out? (yes/no): ", ["yes", "no"])

        #if yes chekout, if no continue loop of asking if they want to add or remove
        if ready == "yes":
            cart.checkout()
            break

        action = ask_choice("Do you want to add or remove? (add/remove): ", ["add", "remove"])
        product = ask_product(products, False)
        amount = ask_amount()
        if action == "add":
            cart.add_item(product, amount)
        else:
            try:
                cart.remove_item(product, amount)
            except KeyError:
                print(f"{product.name} is not in your cart.")

"""
#examples
if __name__ == "__main__":
    apple = Product("Apple", 0.50)
    bread = Product("Bread", 3.25)
    milk = Product("Milk", 4.00)

    cart = Checkout()

    # add items
    cart.add_item(apple, 4)
    cart.add_item(bread, 1)
    cart.add_item(apple, 2)  # adds to the existing quantity -> 6 apples
    cart.view_items()
    # Apple: 6 x $0.50 = $3.00
    # Bread: 1 x $3.25 = $3.25

    # remove some of an item
    print()
    cart.remove_item(apple, 2)
    cart.view_items()
    # Apple: 4 x $0.50 = $2.00
    # Bread: 1 x $3.25 = $3.25

    # remove all of an item
    print()
    cart.remove_item(bread, 1)
    cart.view_items()
    # Apple: 4 x $0.50 = $2.00

    # negative amounts are rejected
    print()
    try:
        cart.add_item(milk, -1)
    except ValueError as e:
        print("Error:", e)

    try:
        cart.remove_item(apple, -1)
    except ValueError as e:
        print("Error:", e)

    # removing a product that is not in the cart is rejected
    try:
        cart.remove_item(milk, 1)
    except KeyError as e:
        print("Error:", e)

    # checkout shows the total and empties the cart
    print()
    cart.add_item(milk, 2)
    cart.checkout()  # Total: $10.00
    print("Items after checkout:", cart.items)  # {}"""
