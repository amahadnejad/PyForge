"""
    Sorted()
"""

# numbers = [34, 12, 78, 5, 45, 21]
# result = sorted(numbers)
# print(result)

# ---

# numbers = [15, 42, 8, 63, 27, 3]
# result = sorted(numbers, reverse=True)
# print(result)

# ----

# names = ['Zahra', 'ALi', 'Reza', 'Amir', "Sara"]
# result = sorted(names)
# print(result)

# ----

# names = ['Zahra', 'Ali', 'Reza', 'Amir', 'Sara']
# result = sorted(names, reverse=True)
# print(result)

# ----

# numbers = [5, 2, 8, 2, 9, 5, 1, 8]
# result = sorted(numbers)
# print(result)

# ----

# scores = (17, 12, 20, 15, 19, 10)
# result = sorted(scores)
# print(result)

# ----

# scores = (17, 12, 20, 15, 19, 10)
# result = sorted(scores, reverse=True)
# print(result)

# ----

# numbers = {45, 12, 78, 5, 34, 21}
# result = sorted(numbers)
# print(result)

# ----

# numbers = {45, 12, 78, 5, 34, 21}
# result = sorted(numbers, reverse=True)
# print(result)

# ----

# words = ['Python', 'AI', 'Django', 'Code', 'Programming']
# result = sorted(words, key=len)
# print(result)

# ----

# words = ['Python', 'AI', 'Django', 'Code', 'Programming']
# result = sorted(words, key=len, reverse=True)
# print(result)

# ----

# students = [
#     {"name": "Ali", "score": 18},
#     {"name": "Sara", "score": 15},
#     {"name": "Reza", "score": 20},
#     {"name": "Mina", "score": 17},
# ]

# result = sorted(students, key=lambda x: x['score'])
# print(result)

# ----

# words = ['Python', 'AI', 'Django', 'Go', 'JavaScripts']
# result = sorted(words, key=lambda x: len(x), reverse=True)
# print(result)

# ----

# students = [
#     {'name': 'Ali', 'score': 18},
#     {'name': 'Sara', 'score': 20},
#     {'name': 'Reza', 'score': 18},
#     {'name': 'Mina', 'score': 20},
# ]

# result = sorted(students, key=lambda x: (-x['score'], x['name']))
# print(result)

# ----

products = [
    {'name': 'Laptop', 'price': 2500},
    {'name': 'Mouse', 'price': 50},
    {'name': 'Phone', 'price': 1200},
    {'name': 'Keyboard', 'price': 150},
]

result = sorted(products, key=lambda x: x['price'])
print(result)



