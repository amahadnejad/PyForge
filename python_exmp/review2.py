"""
    Review 2
"""
from functools import wraps

from types import TracebackType

from types import TracebackType

from types import TracebackType

from types import TracebackType


# Decorators

# def show_result(func):
#     def wrapper(*args, **kwargs):
#         print("Calculating...")
#         result = func(*args, **kwargs)
#         print(f"Result: {result}")
#         return result
#     return wrapper


# @show_result
# def calculate(a, b):
#     return a + b

# result = calculate(10, 20)
# print(result)

# ----

# def logger(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         print("Starting Function...")
#         result = func(*args, **kwargs)
#         return result
#     return wrapper

# @logger
# def multiply(a, b):
#     return a * b

# print(multiply(5, 4))
# print(multiply.__name__)

# ----

# def repeat(times):
#     def my_decorator(func):
#         @wraps(func)
#         def wrapper(*args, **kwargs):
#             print(f"Repeating Function {times} Times.")
#             for _ in range(times):
#                 result = func(*args, **kwargs)
#             return result
#         return wrapper
#     return my_decorator

# @repeat(5)
# def say_hello(name):
#     print(f"Hello {name}")
#     return name

# result = say_hello("Amir")
# print(result)

# ----

# def uppercase(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         result = func(*args, **kwargs)
#         return result.upper()
#     return wrapper

# def show_message(func):
#     def wrapper(*args, **kwargs):
#         print("Executing Function...")
#         result = func(*args, **kwargs)
#         return result
#     return wrapper

# @uppercase
# @show_message
# def greet(name):
#     return f"Hello {name}"

# result = greet("Amir")
# print(result)

# ----

# Context Managers Review

# class Working:
#     def __enter__(self):
#         print("Start Working...")
#     def __exit__(self, exc_type,  exc_value, exc_tb):
#         print("Finish Working...")


# with Working():
#     print("Learning...")

# ----

# class FileManager:
#     def __enter__(self):
#         print("Opening File...")
#         return "File Is Ready!"

    # def __exit__(self, exc_type, exc_val, exc_tb):
    #     print("Closing File...")


# with FileManager() as fm:
#     print(fm)

# ----

# class ErrorHandler:
#     def __enter__(self):
#         print("Starting...")

    # def __exit__(self, exc_type, exc_val, exc_tb):
    #     if exc_type:
    #         print("An Error Occurred!")
    #     else:
    #         print("Finished Successfully!")


# with ErrorHandler() as eh:
#     print("Learning Python...")

# ----

# class FileManager:
#     def __enter__(self):
#         self.file = open("data.txt", 'w')
#         print("File Is Opened!")
#         return self.file

#     def __exit__(self, exc_type, exc_val, exc_tb):
#         self.file.close()
#         print("File Closed!")

# with FileManager() as fm:
#     fm.write("Learning Context Managers!")

# ----

# OOP Review

# class Dog:
#     def make_sound(self):
#         print("Dog Says Woof!")


# class Bird:
#     def make_sound(self):
#         print("Bird Is Singing!")


# def animal_sound(animal):
#     animal.make_sound()

# dog = Dog()
# bird = Bird()
# animal_sound(dog)
# animal_sound(bird)

# ----

# from abc import ABC, abstractmethod

# class Vehicle(ABC):
#     @abstractmethod
#     def start(self):
#         print("Car Is Starting...")

# class Car(Vehicle):
#     def start(self):
#         print("Car Is Starting!")

# class Motorcycle(Vehicle):
#     def start(self):
#         print("Motorcycle Is Starting!")

# car = Car()
# car.start()

# mc = Motorcycle()
# mc.start()

# ----






















