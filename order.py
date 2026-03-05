from abc import ABC, abstractmethod

# Abstract Class
class FoodItem(ABC):
    def __init__(self, name, price):
        self.name = name
        self.__price = price   # Encapsulation

    def get_price(self):
        return self.__price

    @abstractmethod
    def display(self):
        pass


# Inheritance
class Pizza(FoodItem):
    def __init__(self, name, price, topping):
        super().__init__(name, price)
        self.topping = topping

    # Polymorphism
    def display(self):
        print(f"Pizza: {self.name}, Topping: {self.topping}, Price: {self.get_price()}")


class Drink(FoodItem):
    def __init__(self, name, price, size):
        super().__init__(name, price)
        self.size = size

    def display(self):
        print(f"Drink: {self.name}, Size: {self.size}, Price: {self.get_price()}")


class Dessert(FoodItem):
    def __init__(self, name, price, flavor):
        super().__init__(name, price)
        self.flavor = flavor

    def display(self):
        print(f"Dessert: {self.name}, Flavor: {self.flavor}, Price: {self.get_price()}")


# Order Class
class Order:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def order_summary(self):
        total = 0
        print("\n----- Order Summary -----")

        for item in self.items:
            item.display()
            total += item.get_price()

        print("-------------------------")
        print("Total Bill:", total)


# Main Program
order = Order()

n = int(input("Enter number of items to ord.er: "))

for i in range(n):

    print("\n1. Pizza\n2. Drink\n3. Dessert")
    choice = int(input("Select item type: "))

    name = input("Enter item name: ")
    price = int(input("Enter price: "))

    if choice == 1:
        topping = input("Enter topping: ")
        item = Pizza(name, price, topping)

    elif choice == 2:
        size = input("Enter drink size: ")
        item = Drink(name, price, size)

    elif choice == 3:
        flavor = input("Enter flavor: ")
        item = Dessert(name, price, flavor)

    else:
        print("Invalid choice")
        continue

    order.add_item(item)

order.order_summary()