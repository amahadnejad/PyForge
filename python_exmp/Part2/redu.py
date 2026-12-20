"""
    Reduce
"""

from functools import reduce

# numbers = [1, 2, 3, 4, 5]
# result = reduce(lambda x, y: x + y, numbers)
# print(result)

# ----

# numbers = [10, 20, 30, 40, 50]
# result = reduce(lambda x, y: x + y, numbers)
# print(result)

# ----

# numbers = [2, 3, 4, 5]
# result = reduce(lambda x, y: x * y, numbers)
# print(result)

# ----

# numbers = [15, 42, 8, 67, 23]
# result = reduce(lambda x, y: max(x, y), numbers)
# print(result)

# ----

# numbers = [35, 12, 89, 4, 56, 21]
# result = reduce(lambda x, y: min(x, y), numbers)
# print(result)

# ----

# prices = [120, 250, 80, 150, 300]
# result = reduce(lambda x, y: x + y, prices)
# print(result)

# ----

# words = ['Python', 'Django', 'Java']
# result = reduce(lambda x, y: x + len(y), words, 0)
# print(result)

# ----

# scores = [18, 15, 20, 17, 19]
# result = reduce(lambda x, y: x + y, scores)
# print(result)

# ----

# words = ["Python", "is", "awesome"]
# result = reduce(lambda x, y: x + ' ' + y, words)
# print(result)

# ----

# numbers = [10, 15, 20, 25, 30, 35]
# result = reduce(lambda x, y: x + y if y % 2 == 0 else x, numbers, 0)
# print(result)

# ----

# numbers = [10, 25, 30, 15, 45, 5, 50]
# result = reduce(lambda x, y: x + y if y > 20 else x, numbers, 0)
# print(result)

# ----

# scores = [18, 15, 20, 17, 19]
# result = reduce(lambda x, y: x + y, scores)
# print(result)
# print("Avg: ", result / len(scores))

# ----

# numbers = [12, 45, 23, 67, 34, 89, 56]
# result = reduce(lambda x, y: max(x, y), numbers)
# print(result)

# ----

# numbers = [42, 15, 8, 63, 27, 4, 19]
# result = reduce(lambda x, y: min(x, y), numbers)
# print(result)

# ----

# numbers = [2, 3, 4, 5]
# result = reduce(lambda x, y: x * y, numbers)
# print(result)

# ----

words = ['Python', 'Django', 'Java']
result = reduce(lambda x, y: x + len(y), words, 0)
print(result)


