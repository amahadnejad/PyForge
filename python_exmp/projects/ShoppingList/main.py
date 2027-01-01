"""
    Simple Shopping List
"""

class ShoppingList:
    def __init__(self, *items):
        self.shopping_list = {}

        for item, quantity in items:
            self.shopping_list[item] = quantity

    def show(self):
        print("---- Here Is Your List ----")
        for index, (item, quantity) in enumerate(self.shopping_list.items(), start=1):
            print(f"{index}-> {item}: {quantity}")
        print("Done!")


items = []
i = 1

while i < 10:
    input_item = input("> ")

    if input_item == "":
        break

    input_item_quantity = int(input("q > "))
    items.append((input_item, input_item_quantity))
    i += 1


my_list = ShoppingList(*items)
my_list.show()
