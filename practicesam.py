#Model a vending machine. People put money in and buy snacks.

#a Vending machine should have a pre set list of snack and their quantatity and their price
#there will be a method for the user to input money and they will get an output saying they got their snack (and minusing the snack from inventory) if the have ythey have enough money
#


class Snack:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity


class VendingMachine:
    def __init__(self):
        self.snacks = {
            "chips": Snack("chips", 1.50, 5),
            "candy": Snack("candy", 1.00, 10),
            "cookies": Snack("cookies", 2.00, 3),
        }

    def buy(self, snack_name, money):
        snack = self.snacks[snack_name]
        if snack.quantity == 0:
            print(f"Sorry, {snack.name} is out of stock.")
            return None
        elif money < snack.price:
            print(f"Not enough money. {snack.name} costs ${snack.price:.2f}.")
            return None
        else:
            snack.quantity -= 1
            print(f"You got {snack.name}!")
            change = money - snack.price
            if change > 0:
                print(f"You put in too much money. Here is your change: ${change:.2f}.")
            return change

    def show_snacks(self):
        print("Available snacks:")
        for snack in self.snacks.values():
            print(f"  {snack.name} - ${snack.price:.2f} ({snack.quantity} left)")

#Make the vending machine interactable
#when the code runs tell the user what sancks are available and tell them they have 10$ in their wallet
#then let them choose a snack and input how much money they want to put in the machine
#if they put in enough money and the snack is available, they will get the snack and the quantity will be reduced by 1
#if they put too much money they will get a mesage saying their change
#if they dont have enough moeny tell them they dont have enough money and let them try to buy a new snack that they can afford
# the wallet variable should change as the user spends their money
machine = VendingMachine()
wallet = 10.00

while True:
    print()
    machine.show_snacks()
    print(f"You have ${wallet:.2f} in your wallet.")

    choice = input("Which snack do you want? (or 'quit' to stop): ").strip().lower()
    if choice == "quit":
        break
    if choice not in machine.snacks:
        print("That snack isn't in the machine.")
        continue

    try:
        money = float(input("How much money do you want to put in? $"))
    except ValueError:
        print("Please enter a number.")
        continue
    if money > wallet:
        print("You don't have that much money in your wallet.")
        continue

    change = machine.buy(choice, money)
    if change is not None:
        wallet -= money
        wallet += change
        print("here you go enjoy your snack!")

print(f"Goodbye! You have ${wallet:.2f} left.")