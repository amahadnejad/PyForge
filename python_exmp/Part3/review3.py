"""
    Review 3
"""

# class Engine:
#     def start(self):
#         print("Engine Started...")


# class Car:
#     def __init__(self):
#         self.engine = Engine()

    # def start_car(self):
    #     self.engine.start()

# car = Car()
# car.start_car()

# ----

import json

# with open('student.json', 'r') as file:
#     content = json.load(file)

# content['score'] = 18

# with open('student.json', 'w') as file:
    # json.dump(content, file, indent=4)

# print(content)

# ----

# with open("student.json", 'r') as file:
#     content = json.load(file)

# with open('student.json', 'w') as file:
#     content['city'] = "Berlin"
#     json.dump(content, file, indent=4)

# print(content)

# ----

# product = {
#     "name": "Laptop",
#     "price": 1200,
#     "category": "Electronics"
# }

# with open('product.json', 'w') as file:
#     json.dump(product, file, indent=4)

# with open('product.json', 'r') as file:
#     result = json.load(file)

# print(result)

# ----

# Map

# numbers = ['10', '20', '30', '40']
# result = map(int, numbers)
# print(list(result))

# ----

# numbers = [2, 4, 6, 8, 10]
# result = map(lambda x: x ** 2, numbers)
# print(list(result))

# ----

from collections import Counter

# morning = Counter(["apple", "banana", "apple"])
# evening = Counter(["banana", "orange"])
# result = morning + evening
# print(result)

# ----

words = [
    "python", "django", "python",
    "java", "django", 'python',
    'java', 'python'
]

result = Counter(words)
print(result)
most_common = result.most_common()
print(most_common[0][0])