"""
    Simple Shopping List
"""

class ShoppingList:
    def __init__(self, *items):
        self.shopping_list = {}

        for item, quantity in items:
            self.shopping_list[item] = quantity

    def show(self):
        for item, quantity in self.shopping_list.items():
            print(f"{item}: {quantity}")


my_list = ShoppingList(
    ("Apple", 5),
    ("Banana", 3),
    ("Milks", 2)
)
# my_list.show()
print(my_list.shopping_list)