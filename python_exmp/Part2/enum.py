"""
    Enumerate & Zip
"""

# students = ["Ali", "Sara", "Reza", "Mina", "Amir"]
# for index, name in enumerate(students):
#     print(f"{index} {name}")

# ----

# numbers = [12, 7, 24, 9, 18, 5, 30]

# for index, value in enumerate(numbers):
#     if value % 2 == 0:
#         print(f"{index}: {value}")

# ----

# courses = {'Python', 'Django', 'HTML', 'CSS', 'JavaScript'}
# for index, item in enumerate(courses):
#     if len(item) > 4:
#         print(f"{index + 1}: {item}")

# ----

# students = ["Ali", "Reza", "Sara", "Amir", "Nima"]
# for index, item in enumerate(students):
#     if item[0] == "A":
#         print(f"{index}: {item}")

# ----

# products = ["Laptop", "Mouse", "Keyboard", "Monitor"]
# for index, item in enumerate(products, start=10):
#     print(f"{index}: {item}")

# ----

# scores = [15, 18, 12, 20, 17, 9, 19]
# for index, item in enumerate(scores, start=1):
#     if item >= 17:
#         print(f"{index}: {item}")

# ----

# language = "Python"
# for index, item in enumerate(language, start=1):
#     print(f"{index}: {item}")

# ----

# users = {
#     "Ali": 25,
#     "Sara": 22,
#     "Reza": 28,
#     "Amir": 24,
# }

# for index, (name, age) in enumerate(users.items(), start=1):
#     print(f"{index}) {name} : {age}")

# ----

# students = [
#     ["Ali", 18],
#     ["Sara", 20],
#     ["Reza", 16],
#     ["Amir", 19]
# ]

# for index, (name, score) in enumerate(students, start=1):
#     if score >= 18:
#         print(f"{index}) {name}: {score}")

# ----

# names = ["Ali", "Sara", "Reza", "Amir"]
# scores = [18, 20, 15, 19]

# for index, (name, score) in enumerate(zip(names, scores), start=1):
#     print(f"{index}) {name}: {score}")

# ----

# numbers = [10, 20, 30, 40, 50]
# for index, item in enumerate(numbers[::-1], start=1):
#     print(f"{index}: {item}")

# ----

# word = "Python"

# for index, letter in enumerate(word, start=1):
#     print(f"{index}: {letter}")

# ----

# numbers = [12, 7, 25, 8, 30, 15, 42]
# for index, item in enumerate(numbers, start=1):
#     if item > 15:
#         print(f"{index}: {item}")

# ----

# students = {
#     "Ali": 18,
#     "Sara": 20,
#     "Reza": 15,
#     "Mina": 19,
# }

# for index, (name, score) in enumerate(students.items(), start=1):
#     print(f"{index}: {name} - {score}")

# ----

# name = ["Ali", "Sara", "Reza", "Mina"]
# scores = [18, 20, 15, 19]

# for index, (name, score) in enumerate(zip(name, scores), start=1):
#     print(f"{index} - {name} : {score}")

# ----

# students = {
#     "Ali": 18,
#     "Sara": 20,
#     "Reza": 15,
#     "Mina": 19,
# }

# for index, (name, score) in enumerate(students.items(), start=1):
#     print(f"{index}. {name} - {score}")

# ----

# numbers = [12, 7, 24, 9, 18, 5, 30]

# for index, item in enumerate(numbers, start=1):
#     if item % 2 == 0:
#         print(f"{index}) {item}")

# ----

languages = ["Python", "java", "JavaScripts", 'C++', "Django"]
for index, item in enumerate(languages, start=1):
    if len(item) > 4:
        print(f"{index}: {item}")






