"""
    Decorators
"""

from functools import wraps

# def say_hello():
#     print("Hello")


# def execute(func):
#     func()

# execute(say_hello)

# ----

# def show_message():
#     print("Welcome To Pyforge!")


# def run_function(func):
#     func()


# run_function(show_message)

# ----

# def outer_function():
#     def inner_function():
#         print("Hello From Inner Function!")

#     inner_function()

# outer_function()

# ----

# def outer_function():
#     message = "Hello Pyforge!"

    # def inner_function():
    #     print(message)

    # inner_function()


# outer_function()

# ----

# def outer_function():
#     def inner_function():
#         print("Hello From Closure!")

    # return inner_function


# my_function = outer_function()
# my_function()

# ----

# def greet():
#     print("Welcome To PyForge!")


# def execute_function(func):
#     func()


# execute_function(greet)

# ----

# Wrapper Functions

# def my_decorator(func):
#     def wrapper():
#         print("Starting ...")
#         func()
#         print("Finished ...")
#     return wrapper


# def show_message():
#     print("Welcome To PyForge!")


# my_decorator(show_message)()

# ----

# def my_decorator(func):
#     def wrapper():
#         print("Before Execution ...")
#         func()
#         print("After Execution ...")

    # return wrapper


# def say_hello():
#     print("Hello PyForge!")


# say_hello = my_decorator(say_hello)
# say_hello()

# ----

# def my_decorator(func):
#     def wrapper():
#         print("Starting...")
#         func()
#         print("Completed!")

    # return wrapper


# @my_decorator
# def say_hello():
#     print("Hello")

# say_hello()

# ----

# def my_decorator(func):
#     def wrapper(*args, **kwargs):
#         print("Starting...")
#         func(*args, **kwargs)
#         print("Completed!")

    # return wrapper


# @my_decorator
# def greet(name):
#     print(f"Hello {name}")


# greet('Amir')

# ----

# def my_decorator(func):
#     def wrapper(*args, **kwargs):
#         print("Starting...")
#         result = func(*args, **kwargs)
#         print("Completed!")
#         return result
#     return wrapper


# @my_decorator
# def multiply(a, b):
#     return a * b


# result = multiply(5, 4)
# print(f"Result: {result}")

# ----


# def logger(func):
#     def wrapper():
#         print("Before Functions...")
#         func()
#         print("After Functions...")

    # return wrapper


# @logger
# def show_message():
#     print("Welcome To PyForge!")


# show_message()

# ----

# def logger(func):
#     def wrapper(*args, **kwargs):
#         print("Function Starts...")
#         result = func(*args, **kwargs)
#         print("Function Completed...")
#         return result

    # return wrapper


# @logger
# def calculate(a, b):
#     print(a + b)


# calculate(10, 20)

# ----

# def my_decorator(func):
#     @wraps(func)
#     def wrapper():
#         print("Hello")
#         func()

    # return wrapper


# @my_decorator
# def say_hello():
#     print("Hello Amir")


# print(say_hello.__name__)


# ----


# def my_decorator(func):
#     @wraps(func)
#     def wrapper():
#         print("Starting...")
#         func()

    # return wrapper


# @my_decorator
# def greet():
#     """
#         This Function Will Say Hello Pyforge!
#     """
#     print("Hello Pyforge!")


# print(greet.__name__)
# print(greet.__doc__)
# greet()

# ----


# def uppercase_decorator(func):
#     def wrapper():
#         result = func()
#         print("Updating Sentence!")
#         result = result.upper()
#         print("DONE!")
#         return result

    # return wrapper


# @uppercase_decorator
# def get_message():
#     return "hello python"


# print(get_message())

# ----

# def my_decorator(func):
#     def wrapper(*args, **kwargs):
#         print("Function Started...")
#         result = func(*args, **kwargs)
#         print("Function Finished...")
#         return result
#     return wrapper


# @my_decorator
# def calculate_sum(a, b):
#     return a + b


# print(calculate_sum(10, 20))

# ----

# def logger(func):
#     def wrapper(*args, **kwargs):
#         print("Function Is Starting...")
#         result = func(*args, **kwargs)
#         print("Function Is Finished...")
#         return result

    # return wrapper



# @logger
# def calculate(a, b):
#     return a * b


# print(calculate(10, 30))

# ----


# def repeat(times):
#     def decorator(func):
#         def wrapper():
#             for _ in range(times):
#                 func()

    #     return wrapper
    # return decorator


# @repeat(3)
# def say_hello():
#     print("Hello")


# say_hello()

# ----

# def repeat(times):
#     def decorator(func):
#         def wrapper():
#             for _ in range(times):
#                 func()
#         return wrapper
#     return decorator


# @repeat(5)
# def show_message():
#     print("Welcome To Pyforge!")


# show_message()


# ----


# def logger(func):
#     def wrapper(*args, **kwargs):
#         print("Calling Functions...")
#         result = func(*args, **kwargs)
#         print("Calling Finished...")
#         return result
#     return wrapper


# @logger
# def calculate(a, b, operation='add'):
#     if operation == 'add':
#         return a + b
#     return a - b


# print(calculate(10, 5))
# print(calculate(10, 5, operation='subtract'))

# ----


# def uppercase(func):
#     def wrapper():
#         result = func()
#         return result.upper()
#     return wrapper


# def exclamation(func):
#     def wrapper():
#         result = func()
#         return result + "!!!"
#     return wrapper


# @exclamation
# @uppercase
# def message():
#     return "Learning Python"


# print(message())

# ----

# def my_decorator(func):
#     def wrapper():
#         print("Starting...")
#         result = func()
#         return result
#
#     return wrapper


# @my_decorator
# def get_number():
#     return 100


# print(get_number())

# ----
