# Zip Functions

# products = ["Laptop", "Mouse", "Keyboard"]
# prices = [800, 20, 50]
# for product, price in zip(products, prices):
#     print(f"{product}: {price}")

# ----

# names = ["Ali", "Sara", "Reza"]
# ages = [22, 25, 20]
# cities = ["Tehran", "Shiraz", "Tabriz"]

# for name, age, city in zip(names, ages, cities):
#     print(f"{name}: {age} at {city}")

# ----

# keys = ["name", "age", "city"]
# values = ["Ali", 22, "Tehran"]
# result = zip(keys, values)
# print(dict(result))  # Convert Zip To Dict

# ----

# names = ["Ali", "Sara", "Reza", "Amir"]
# scores = [18, 20, 15]

# for name, score in zip(names, scores):
#     print(f"{name}: {score}")

# ----

# a = [1, 2, 3, 4, 5]
# b = ["A", "B"]
# for a, b in zip(a, b):
#     print(a, b)

# ----

# names = ["ALi", "Sara", "Reza"]
# ages = [22, 25, 20]
# print(list(zip(names, ages)))

# ----

# names = ["Ali", "Sara", "Reza", "Amir"]
# scores = [15, 19, 12, 20]

# for name, score in zip(names, scores):
#     if score >= 18:
#         print(f"{name}: {score}")

# ----

# names = ["Ali", "Sara", "Reza"]
# ages = [22, 25, 20]
# jobs = ["Developer", "Designer", "Programmer"]

# for name, age, job in zip(names, ages, jobs):
#     print(f"{name}: {age} - {job}")

# ----

# data = [("Ali", 22),
#         ("Sara", 25),
#         ("Reza", 20)
#         ]

# names, ages = zip(*data)
# print(names)
# print(ages)

# ----

# subjects = ["Python", "Django", "Javascripts"]
# scores = [18, 20, 16]

# result = dict(zip(subjects, scores))
# print(result)

# ----

# students = ["Ali", 'Sara', "Reza", "Amir"]
# scores = [18, 15, 20, 17]

# for student, score in zip(students, scores):
#     if score >= 18:
#         print(f"{student}: {score}")

# ----

# students = ["Ali", "Reza", "Sara", "Mina"]
# scores = [15, 19, 17, 20]

# for student, score in zip(students, scores):
#     if score >= 18:
#         print(f"{student}: {score}")

# ----

# students = ["Ali", "Sara", "Reza"]
# scores = [16, 19, 14]
# cities = ["Tehran", "Shiraz", "Tabriz"]

# for student, score, city in zip(students, scores, cities):
#     if score > 15:
#         print(f"{student}: {score} - {city}")

# ----

products = ["laptop", "Mouse", "Keyboard"]
prices = [1200, 25, 75]

result = dict(zip(products, prices))
print(result)






