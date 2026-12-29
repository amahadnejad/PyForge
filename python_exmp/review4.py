"""
    Review: Map, JSON
"""

# numbers = ['120', '250', '400', '550']
# result = map(int, numbers)
# print(list(result))

# ----

import json

# with open("student.json", 'r') as file:
#     content = json.load(file)

# content['grade'] = 19

# with open("student.json", 'w') as file:
#     json.dump(content, file, indent=4)

# print(content)
# print('Done!')

# ----

# with open('student.json', 'r') as file:
#     content = json.load(file)

# content['city'] = 'Berlin'

# with open('student.json', 'w') as file:
#     json.dump(content, file, indent=4)

# print(content)

# ----

students = [
    {"name": 'John', "age": 25, "grade": 20},
    {"name": 'Mac', "age": 21, "grade": 16},
    {"name": 'Larry', "age": 29, "grade": 18},
]

with open('student.json', 'w') as file:
    json.dump(students, file, indent=4)




