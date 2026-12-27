"""
    Quick Review
"""

# Decorators

# def my_decorator(func):
#     def wrapper():
#         result = func()
#         print("Function Executed !")
#         return result
#     return wrapper


# @my_decorator
# def get_number():
#     return 100

# print(get_number())

# ----

# def uppercase_decorator(func):
#     def wrapper(word):
#         print("Working...")
#         result = func(word)
#         return result.upper()
#     return wrapper

# @uppercase_decorator
# def get_message(word):
#     return word

# print(get_message("python"))

# ----

# def logger(func):
#     def wrapper(*args, **kwargs):
#         print("function Is Running!")
#         result = func(*args, **kwargs)
#         return result
#     return wrapper


# @logger
# def multiply(a, b):
#     return a * b

# print(multiply(5, 6))

# ----
# import time

# def time_decorator(func):
#     def wrapper(*args, **kwargs):
#         print("Function Starting...")
#         start_time = time.time()
#         result = func(*args, **kwargs)
#         end_time = time.time()
#         print(f"Function Completed in {end_time - start_time} seconds.")
#         return result
#     return wrapper


# @time_decorator
# def slow_function():
#     time.sleep(2)
#     return "Done!"

# print(slow_function())

# ----

# def call_counter(func):
#     func_count = 0
#     def wrapper(*args, **kwargs):
#         print("Starting...")
#         nonlocal func_count
#         func_count += 1
#         print("Calling function", func_count)
#         result = func(*args, **kwargs)
#         return result
#     return wrapper


# @call_counter
# def greet(name):
#     return f"Hello, {name}!"

# greet("John")
# greet("John")
# greet("John")

# ----

# def admin_only(func):
#     def wrapper(role, *args, **kwargs):
#         if role == "admin":
#             result = func(*args, **kwargs)
#             return result
#         else:
#             return "Access Denied!"
#     return wrapper


# @admin_only
# def delete_user(username):
#     return f"User {username} has been deleted!"


# print(delete_user("admin", "Amir"))
# print(delete_user("guest", "Amir"))

# ----

# def repeat(times):
#     def decorator(func):
#         def wrapper(*args, **kwargs):
#             result = None
#             for _ in range(times):
#                 result = func(*args, **kwargs)
#             return result
#         return wrapper
#     return decorator


# @repeat(3)
# def say_hello(name):
#     print(f"Hello {name}!")

# say_hello("John")

# ----

# from functools import wraps

# def my_decorator(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         return func(*args, **kwargs)
#     return wrapper


# @my_decorator
# def greet():
#     """
#         This Function Returns a greeting
#     """
#     return "Hello World"

# print(greet.__name__)
# print(greet.__doc__)

# ----

# Enumerate

# numbers = [10, 20, 30, 40, 50]
# for index, value in enumerate(reversed(numbers), start=1):
#     print(index, value)

# ----

# numbers = [12, 7, 25, 8, 30, 15]
# for index, value in enumerate(numbers, start=1):
#     if value > 10:
#         print(index, value)

# ----

# names = ["Ali", "Sara", "Reza", "Mina", "Amir"]
# for index, item in enumerate(names, start=1):
#     if len(item) > 3:
#         print(index, item)

# ----

# students = {
#     "Ali": 18,
#     "Sara": 20,
#     "Reza": 16,
#     "Mina": 19
# }

# for index, (name, score) in enumerate(students.items(), start=1):
#     print(index, name, score)

# ----

# numbers = [10, 20, 30, 40, 50]
# result = [(index, item * index) for index, item in enumerate(numbers, start=1)]
# print(result)

# ----

# Comprehension

# numbers = [3, 7, 10, 14, 18, 21, 25, 30]
# even_numbers = [i for i in numbers if i % 2 == 0]
# print(even_numbers)

# ----

# numbers = [2, 5, 8, 11, 14, 17, 19]
# squares = [i ** 2 for i in numbers if i > 10]
# print(squares)

# ----

# names = ["amir", "sara", "reza", "mina", "ali"]
# upper_name = [i.upper() for i in names]
# print(upper_name)

# ----

# numbers = [5, 10, 15, 20, 25, 30, 35, 40]
# result = [i for i in numbers if i % 10 == 0 and i > 10]
# print(result)

# ----

# numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# result = [num * 2 if num % 2 == 0 else num * 3 for num in numbers]
# print(result)

# ----

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# flattened = [number for row in matrix for number in row]
# print(flattened)

# ----

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# result = [num for row in matrix for num in row if num > 4]
# print(result)

# ----

# numbers= [2, 4, 6, 8, 10]
# squares = {i: i ** 2 for i in numbers}
# print(squares)
# print(type(squares))

# ----

# numbers = [3, 5, 8, 10, 12, 15, 20]
# even_squares = {num: num ** 3 for num in numbers if num % 2 == 0}
# print(even_squares)

# ----

# numbers = [10, 15, 20, 25, 30, 35]
# result = {num: "Even" if num % 2 == 0 else "Odd" for num in numbers}
# print(result)

# ----

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# result = {i: i ** 2 for i in numbers if i % 2 == 0}
# print(result)

# ----

# numbers = [1, 2, 2, 3, 4, 4, 5, 6, 6, 7]
# squares = {i ** 2 for i in numbers if i > 3}
# print(squares)

# ----

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# flattened = [item for row in matrix for item in row]
# print(flattened)

# ----

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# result = [item for row in matrix for item in row if item % 2 == 0]
# print(result)

# ----

# students = ["Ali", "Reza", "Sara"]
# scores = [18, 15, 20]
# result = {name: score for name, score in zip(students, scores)}
# print(result)

# ----

# words = ['python', 'django', 'machine', 'Learning']
# result = [word.upper() for word in words if len(word) > 6]
# print(result)

# ----

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# result = [num ** 2 for row in matrix for num in row if num % 2 == 0]
# print(result)

# ----

# students = {
#     "Ali": 18,
#     "Sara": 15,
#     "Reza": 20,
#     "Mina": 17,
#     "Amir": 12
# }

# passed_students = {name: score for name, score in students.items() if score >= 17}
# print(passed_students)

# ----

# numbers = {1, 2, 2, 3, 4, 4, 5, 6, 6, 7, 8}
# result = {num ** 2 for num in numbers if num % 2 == 0}
# print(result)

# ----

# scores = {12, 18, 15, 20, 9, 17, 14}
# result = (score * 2 for score in scores if score >= 17)
# print(list(result))

# ----

# students = [
#     ['Ali', 18],
#     ['Sara', 20],
#     ['Reza', 16],
#     ['Amir', 19]
# ]

# result = [f"{index}: {student[0]} - {student[1]}" for index, student in enumerate(students, start=1) if student[1] >= 18]
# print(result)

# ----

# products = [
#     ["Laptop", 1200],
#     ["Mouse", 25],
#     ["Keyboard", 75],
#     ["Monitor", 300],
#     ["USB", 10],
# ]
# result = [f"{index}: {product[0]} : ${product[1]}" for index, product in enumerate(products, start=1) if product[1] > 50]
# print(result)

# ----

# students = [
#     ["Ali", 18],
#     ["Sara", 15],
#     ["Reza", 20],
#     ["Amir", 12],
#     ["Mina", 19],
# ]

# result = {index: student[0] for index, student in enumerate(students, start=1) if student[1] >= 18}
# print(result)

# ----

# categories = [
#     ["Laptop", "Mouse", "Keyboard"],
#     ["Monitor", "USB", "Webcam"],
#     ["Phone", "Tablet", "Charger"]
# ]

# result = [f"Category: {category_index} - {product}" for category_index, category in enumerate(categories, start=1)
#           for product in category if len(product) > 5 ]
# print(result)

# ----

# students = [
#     {"name": "Ali", "scores": [18, 20, 16]},
#     {"name": "Sara", "scores": [12, 15, 14]},
#     {"name": "Reza", "scores": [19, 20, 18]},
#     {"name": "Amir", "scores": [17, 16, 15]},
#     {"name": "Mina", "scores": [20, 19, 18]},
# ]

# result = {index: student['name'] for index, student in enumerate(students, start=1)
#           if sum(student['scores']) / len(student['scores']) >= 18}
# print(result)

# ----
