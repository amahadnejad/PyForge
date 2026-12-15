"""
    Map & Filter
"""

# numbers = [2, 4, 6, 8]
# result = map(lambda x: x * 2, numbers)
# print(list(result))

# ----

# numbers = [3, 5, 7, 9, 11]
# result = map(lambda x: x * 3, numbers)
# print(list(result))

# ----

# words = ["python", "django", "java", "html"]
# result = map(lambda x: x.upper(), words)
# print(list(result))

# ----

# words = ["Python", "Django", "Java", "JavaScript"]
# result = map(lambda x: len(x), words)
# print(list(result))

# ----

# prices = [100, 250, 400, 550]
# result = map(lambda x: round(x * 1.1, 2), prices)
# print(list(result))

# ----

# numbers = ["10", "20", "30", "40", "50"]
# result = map(lambda x: int(x), numbers)
# print(list(result))

# ----
# -> filter

# numbers = [3, 8, 12, 15, 20, 25, 30, 33]
# result = filter(lambda x: x % 2 == 0, numbers)
# print(list(result))

# ----

# languages = ["Python", "Go", "Java", "JavaScripts", "C", "Django"]
# result = filter(lambda x: len(x) > 4, languages)
# print(list(result))

# ----

# scores = [12, 18, 15, 20, 9, 17, 14, 19]
# result = filter(lambda x: x >= 17, scores)
# print(list(result))

# ----

# names = ["ALi", "Amir", "Sara", "Arman", "Reza", "Ahmad"]
# result = filter(lambda x: x.startswith('A'), names)
# print(list(result))

# ----

# numbers = [-10, 5, -3, 8, -20, 15, 0, 7]
# result = filter(lambda x: x < 0, numbers)
# print(list(result))

# ----

# students = [
#     {"name": "Ali", "score": 18},
#     {"name": "Sara", "score": 14},
#     {"name": "Amir", "score": 20},
#     {"name": "Reza", "score": 12},
#     {"name": "Mina", "score": 19},
# ]

# result = filter(lambda x: x['score'] >= 18, students)
# print(list(result))

# ----

# products = [
#     {"name": "Laptop", "price": 1200},
#     {"name": "Mouse", "price": 50},
#     {"name": "Keyboard", "price": 150},
#     {"name": "Monitor", "price": 300},
# ]

# result = filter(lambda x: x['price'] > 100, products)
# print(list(result))

# ----

# languages = [
#     "Python",
#     "Java",
#     "javaScripts",
#     "Go",
#     "Django",
#     "C"
# ]

# result = filter(lambda x: len(x) > 5, languages)
# print(list(result))

# ----

# numbers = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
# result = filter(lambda x: x > 20 and x % 2 == 0, numbers)
# print(list(result))

# ----

# students = [
#     ("Ali", 18),
#     ("Reza", 14),
#     ("Sara", 20),
#     ("Amir", 16),
#     ("Mina", 19),
# ]

# result = filter(lambda x: x[1] >= 17, students)
# print(list(result))

# ----

# employees = [
#     {"name": "Ali", "age": 25, "salary": 3000},
#     {"name": "Sara", "age": 30, "salary": 5000},
#     {"name": "Reza", "age": 22, "salary": 2500},
#     {"name": "Mina", "age": 28, "salary": 4500},
#     {"name": "Amir", "age": 35, "salary": 6000},
# ]

# result = filter(lambda x: x['age'] > 25 and x['salary'] >= 4500, employees)
# print(list(result))

# ----

# students = [
#     {"name": "Ali", "scores": {"Python": 19}},
#     {"name": "Sara", "scores": {"Python": 16}},
#     {"name": "Reza", "scores": {"Python": 20}},
#     {"name": "Mina", "scores": {"Python": 17}},
# ]

# result = filter(lambda x: x['scores']['Python'] > 18, students)
# print(list(result))

# ----

# numbers = [5, 12, 15, 20, 25, 30, 35, 40, 45, 50]
# result = filter(lambda x: x > 20 and x % 2 == 0, numbers)
# print(list(result))

# ----

# words = ["Python", "Java", "Django", "Go", "JavaScripts", "C"]
# result = filter(lambda x: len(x) > 4, words)
# print(list(result))

# ----

# products = [
#     {"name": "Laptop", 'price': 1200, "stock": 5},
#     {"name": "Mouse", 'price': 25, "stock": 20},
#     {"name": "KeyBoard", 'price': 80, "stock": 0},
#     {"name": "Monitor", 'price': 300, "stock": 8},
# ]

# result = filter(lambda x: x['price'] > 100 and x['stock'] > 0, products)
# print(list(result))





