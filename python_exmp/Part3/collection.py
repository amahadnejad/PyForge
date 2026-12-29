"""
    Collections
"""

from collections import Counter

# fruits = ['apple', 'banana', 'apple', 'orange', 'banana', 'apple']
# result = Counter(fruits)
# print(result)

# ----

# colors = ['red', 'blue', 'red', 'green', 'blue', 'red', 'yellow']
# result = Counter(colors)
# print(result)

# ----

# numbers = [1, 2, 2, 3, 3, 3, 4]
# result = Counter(numbers)
# print(result.most_common(2))

# ----

# scores = [18, 15, 20, 18, 17, 20, 18, 15, 20, 20]
# result = Counter(scores)
# print(result.most_common(2))

# ----

# stock = Counter(["pen", "pen", "book", "pen", "book"])
# sold = Counter(["pen", "book"])
# stock.subtract(sold)
# print(stock)

# ----

# scores = Counter([18, 20, 18, 15])
# new_scores = [20, 20, 17, 18]
# scores.update(new_scores)
# print(scores)

# ----

# animals = Counter({
#     "cat": 3,
#     "dog": 2,
#     "bird": 1
# })
# result = list(animals.elements())
# print(result)

# ----

# items = Counter(["apple", "banana", "apple", "orange"])
# print(items.total())

# ----

# scores = Counter([18, 20, 15, 18, 20, 17, 18, 20])
# result = scores.total()
# print(result)

# ----

# inventory = Counter(["pen", "book", "pen", "pencil"])
# backup = inventory.copy()
# print(backup)

# ----

# sales = {
#     "laptop": 3,
#     "phone": 5,
#     "tablet": 2
# }

# sales_counter = Counter(sales)
# print(sales_counter)

# ----

# morning = Counter({
#     "coffee": 2,
#     "tea": 3,
#     "water": 1
# })

# evening = Counter({
#     "coffee": 1,
#     "tea": 2,
#     "juice": 4
# })

# result = morning + evening
# print(result)

# ----

# stock = Counter({
#     "apple": 10,
#     "banana": 8,
#     "orange": 5
# })

# sold = Counter({
#     "apple": 3,
#     "banana": 2,
#     "orange": 1
# })

# result = stock - sold
# print(result)

# ----

# first = Counter({
#     "apple": 5,
#     "banana": 3,
#     "orange": 4
# })
# second = Counter({
#     "apple": 2,
#     "banana": 6,
#     "grape": 3
# })

# common = first & second
# print(common)

# ----

# first = Counter({
#     "apple": 5,
#     "banana": 3,
#     "orange": 4
# })
# second = Counter({
#     "apple": 2,
#     "banana": 6,
#     "grape": 3
# })

# result = first | second
# print(result)

# ----

# votes = Counter({
#     "Ali": 12,
#     "Reza": 8,
#     "Taha": 15,
#     "Amir": 5,
#     "Omid": 10
# })

# top_three = votes.most_common(3)
# print(top_three)

# ----

# fruits = Counter({
#     "apple": 3,
#     "banana": 2,
#     "orange": 1
# })

# result = fruits.elements()
# print(list(result))

# ----

fruits = Counter({
    "apple": 3,
    "banana": 2
})

new_fruits = ["apple", "orange", "banana", "orange", "orange"]
fruits.update(new_fruits)
print(fruits)





