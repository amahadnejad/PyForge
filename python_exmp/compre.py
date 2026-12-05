"""
    Comprehensions
"""

# squares = [i ** 2 for i in range(1, 11)]
# print(squares)

# ----

# even_numbers = [i for i in range(1, 31) if i % 2 == 0]
# print(even_number)

# ----

# results = [i ** 2 for i in range(1, 21) if i > 10]
# print(results)

# ----

# matrix = [[1, 2], [3, 4], [5, 6]]
# result = [num for row in matrix for num in row]
# print(result)

# ----

# numbers = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# result = [num for row in numbers for num in row]
# print(result)

# ----

# words = ["hello", 'python', 'world', 'code']
# result = [word.upper() for word in words]
# print(result)

# ----

# words = ["python", 'java', 'go', 'django', 'c']
# result = [i for i in words if len(i) > 3]
# print(result)

# ----

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# result = ["Even" if i % 2 == 0 else "Odd" for i in numbers]
# print(result)

# ----

# Set

# numbers = {i for i in range(1, 11) if i % 2 == 0}
# print(numbers)

# ----

# names = ["Amir", "Reza", 'Ali', "Amir", "Reza", "Sara"]
# result = {i for i in names}
# print(result)

# ----

# numbers = {i ** 2 for i in range(1, 11)}
# print(numbers)
# print(sorted(numbers))

# ----

# numbers = {i ** 3 for i in range(1, 21) if i % 2 == 0}
# print(numbers)

# ----

# words = ['python', 'django', 'java', 'go', 'flask', 'c']
# result = {word.upper() for word in words if len(word) > 3}
# print(result)

# ----

# numbers = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
# result = {i for i in numbers if i > 20 and i % 5 == 0}
# print(result)

# ----

# matrix = [
#     [10, 20, 30],
#     [20, 40, 50, ],
#     [30, 60, 70],
# ]

# result = {num for row in matrix for num in row if num > 30}
# print(result)

# ----

# Dictionary Comprehension

# numbers = [1, 2, 3, 4, 5, 6]
# result = {i: i**2 for i in numbers}
# print(result)

# ----

# numbers = [10, 15, 20, 25, 30, 35, 40]
# result = {i: i * 3 for i in numbers if i > 20}
# print(result)

# ----

# words = ['apple', 'banana', 'orange', 'kiwi', 'grape']
# result = {i: len(i) for i in words}
# print(result)

# ----

# student = {
#     'Ali': 18,
#     'Reza': 12,
#     'Sara': 20,
#     'Amir': 9,
#     'Mina': 16,
# }

# result = {i: j for i, j in student.items() if j >= 15}
# print(result)

# ----

# products = {
#     "Laptop": 1000,
#     "Phone": 500,
#     "Tablet": 300,
#     "Monitor": 400,
# }

# result = {
#     name: price * 1.2 for name, price in products.items()
# }

# print(result)

# ----

# students = {
#     'Ali': 18,
#     'Reza': 12,
#     'Sara': 20,
#     'Amir': 9,
#     'Mina': 16
# }

# result = {key: 'Passed' if value >= 10 else "Failed" for key, value in students.items()}
# print(result)

# ----

# multiplication_table = {
#     x: {
#         y: x * y
#         for y in range(1, 4)
#     }
#     for x in range(1, 4)
# }

# print(multiplication_table)

# ----
# Generator Expression

# numbers = (x * 2 for x in range(5))
# print(numbers)
# print(next(numbers))
# print(next(numbers))
# print(next(numbers))
# print(next(numbers))
# print(next(numbers))

# ----

# numbers = (i ** 2 for i in range(1, 11))
# print(next(numbers))
# print(next(numbers))
# print(next(numbers))

# ----

# odd_numbers = (i ** 3 for i in range(1, 20) if i % 2 != 0)
# for number in odd_numbers:
#     print(number, end=' ')

# ----

# numbers = (i ** 2 for i in range(1, 11) if i % 2 == 0)
# print(sum(numbers))

# ----

# numbers = (i ** 3 for i in range(1, 11))
# print(list(numbers))

# ----

# even_check = (i % 2 == 0 for i in range(1, 11))
# print(any(even_check))
# print(all(even_check))

# ----

# even_squares = (i ** 2 for i in range(1, 16) if i % 2 == 0)
# results = list(even_squares)
# print(max(results))
# print(min(results))

# ----

# numbers = (i ** 2 for i in range(1, 31) if i % 3 == 0)
# result = list(numbers)
# print(f"-> {result}")
# print(f"Sum: {sum(result)}")
# print(f"Max: {max(result)}")
# print(f"Min: {min(result)}")

# ----

# students = [
#     {'name': "Ali", "score": 18},
#     {'name': "Sara", "score": 15},
#     {'name': "Reza", "score": 20},
#     {'name': "Mina", "score": 12},
#     {'name': "Arman", "score": 17},
#     {'name': "Neda", "score": 15},
# ]

# result = [i['name'] for i in students if i['score'] > 15]
# print(result)

# ----

# unique_scores = {i['score'] for i in students}
# print(unique_scores)

# ----

# new_students = {i['name']: i['score'] for i in students}
# print(new_students)

# ----

# scores = [12, 18, 15, 20, 17, 9, 19, 14]

# passed_scores = (i for i in scores if i >= 17)
# for i in passed_scores:
#     print(i, end=' ')

# ----

students = [
    {"name": "Ali", "score": 18, "course": "Python"},
    {"name": "Sara", "score": 15, "course": "Django"},
    {"name": "Reza", "score": 20, "course": "Python"},
    {"name": "Mina", "score": 17, "course": "HTML"},
    {"name": "Nima", "score": 14, "course": "Django"},
]

passed_students = [i['name'] for i in students if i['score'] >= 17]
print(passed_students)

courses = {i['course'] for i in students}
print(courses)

passed_students2 = {i['name']: i['score'] for i in students if i['score'] >= 17}
print(passed_students2)

result = (i['score'] for i in students if i['score'] >= 17)
for i in result:
    print(i, end=' ')

