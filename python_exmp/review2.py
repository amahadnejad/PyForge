"""
    Review 2
"""

# Decorators

def show_result(func):
    def wrapper(*args, **kwargs):
        print("Calculating...")
        result = func(*args, **kwargs)
        print(f"Result: {result}")
        return result
    return wrapper


@show_result
def calculate(a, b):
    return a + b

result = calculate(10, 20)
print(result)


