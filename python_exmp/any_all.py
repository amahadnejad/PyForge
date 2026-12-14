"""
    any() & all()
"""

# numbers = [2, 4, 6, 9]
# result = any(num > 5 for num in numbers)
# print(result)

# ----

# scores = [12, 14, 17, 19, 10]
# result = any(num > 18 for num in scores)
# print(result)

# ----

# ages = [20, 25, 18, 30, 22]
# result = all(age >= 18 for age in ages)
# print(result)

# ----

# scores = [15, 18, 20, 12, 19]
# result = any(score > 19 for score in scores)
# result2 = all(score > 10 for score in scores)
# print(result)
# print(result2)

# ----

# users = ["Ali", "Reza", "", "Sara"]

# result = any(name == "" for name in users)
# result2 = all(name != "" for name in users)
# print(result)
# print(result2)

# ----

# products = [True, True, False, True]

# result = any(item for item in products)
# result2 = all(item for item in products)
# print(result)
# print(result2)

# ----

# scores = [18, 15, 20, 17, 19]
# result = any(score < 10 for score in scores)
# result2 = all(score >= 15 for score in scores)
# print(result)
# print(result2)

# ----

# passwords = ["python123", "django456", "", "backend789"]
# result = any(password == "" for password in passwords)
# result2 = all(password == "" for password in passwords)
# print(result)
# print(result2)

# ----

# numbers = [12, 18, 24, 30, 36]
# result = any(i > 30 for i in numbers)
# result2 = all(i % 2 == 0 for i in numbers)
# print(result)
# print(result2)

# ----

# users = [
#     {"name": "Ali", "active": True},
#     {"name": "Sara", "active": True},
#     {"name": "Reza", "active": False},
# ]

# result = any(i["active"] for i in users)
# result2 = all(i['active'] for i in users)
# print(result)
# print(result2)

# ----

orders = [
    {"product": "Laptop", "paid": True},
    {"product": "Mouse", "paid": True},
    {"product": "Keyboard", "paid": False},
    {"product": "Monitor", "paid": True},
]

result = any(i['paid'] for i in orders)
result2 = all(i['paid'] for i in orders)
print(result)
print(result2)


