"""
    Review 2
"""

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

from functools import wraps

def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Starting Function...")
        result = func(*args, **kwargs)
        return result
    return wrapper

@logger
def multiply(a, b):
    return a * b

print(multiply(5, 4))
print(multiply.__name__)






