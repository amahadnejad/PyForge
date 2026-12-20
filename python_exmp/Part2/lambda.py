# Lambda Functions

# multiply = lambda a, b: a * b
# print(multiply(6, 7))

# ----

# square = lambda number: number ** 2
# print(square(8))

# ----

# result = lambda number: "Even" if number % 2 == 0 else "Odd"
# print(result(10))
# print(result(7))

# ----

# maximum = lambda a, b, c: max(a, b, c)
# print(maximum(10, 25, 30))

# ----

# result = lambda text: len(text)
# print(result("Python"))

# ----

# uppercase = lambda word: word.upper()
# print(uppercase("pyforge"))

# ----

# is_positive = lambda number: True if number > 0 else False
# print(is_positive(5))
# print(is_positive(-3))

# ----

# numbers = [2, 4, 6, 8, 10]
# double = lambda number: number * 2
# result = list(map(double, numbers))
# print(result)

# ----

# numbers = [3, 8, 12, 15, 20, 23, 30]
# check = list(filter(lambda number: number > 15, numbers))
# print(check)

# ----

# numbers = [2, 5, 8, 1, 14, 17, 20]
# even_numbers = filter(lambda number: number % 2 == 0, numbers)
# result = list(map(lambda number: number * 2, even_numbers))
# print(result)

# ----

# numbers = [5, 2, 9, 1, 7]
# numbers.sort(key=lambda x: x)
# print(numbers)

# ----

# students = [
#     ("Ali", 18),
#     ("Reza", 15),
#     ("Sara", 20),
#     ("Amir", 17),
# ]

# students.sort(key=lambda student: student[1], reverse=True)
# print(students)

# ----

# prices = [100, 200, 300, 400, 500]
# result = list(map(lambda x: x * 1.2, prices))
# print(result)

# ----

# numbers = [12, 25, 30, 45, 50, 63, 70]
# result = list(filter(lambda x: x > 30, numbers))
# print(result)

# ----

# numbers = [2, 5, 8, 11, 14, 17, 20]
# even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
# result = list(map(lambda x: x ** 2, even_numbers`))
# print(result)

# ----

# people = [
#     {"name": "Ali", "age": 25},
#     {"name": "Sara", "age": 19},
#     {"name": "Reza", "age": 30},
#     {"name": "Amir", "age": 22},
# ]

# result = sorted(people, key=lambda x: x['age'], reverse=True)
# print(result)

# ----

# numbers = [12, 7, 25, 30, 9, 18, 41, 50]
# result = list(filter(lambda x: x > 20, numbers))
# print(result)

# ----

# prices = [100, 200, 350, 500, 800]
# result = list(map(lambda x: x * 1.1, prices))
# print(result)

# ----

# products = [
#     {'name': 'Laptop', 'price': 2500},
#     {'name': 'Phone', 'price': 1200},
#     {'name': 'Monitor', 'price': 800},
#     {'name': 'Keyboard', 'price': 150},
# ]

# result = max(products, key=lambda x: x['price'])
# print(result)

# ----

# people = [
#     {"name": "Ali", 'age': 25},
#     {"name": "Sara", 'age': 19},
#     {"name": "Reza", 'age': 32},
#     {"name": "Mina", 'age': 22},
# ]

# result = sorted(
#     people,
#     key=lambda x: x['age'], reverse=True
# )
# print(result)

# ----

# numbers = [12, 5, 18, 7, 24, 9, 30, 11]
# result = filter(lambda x: x > 10 and x % 2 == 0, numbers)
# print(list(result))

# ----

# prices = [100, 250, 400, 550, 800]
# result = list(map(lambda x: x * 1.15, prices))
# print(result)

# ----

