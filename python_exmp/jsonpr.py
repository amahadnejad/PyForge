"""
    JSON 
"""

import json

# student = {
#     "name": "Amir",
#     "age": 22,
#     'language': "Python"
# }

# result = json.dumps(student)
# print(result)
# print(type(result))

# ----

# product = {
#     "name": "Laptop",
#     "price": 1200,
#     "brand": "Lenovo"
# }

# result = json.dumps(product)
# print(result)
# print(type(result))

# ----


# json_data = '{"name": "Amir", "age": 22, "language": "Python"}'
# result = json.loads(json_data)
# print(result)
# print(type(result))

# ----

# student = {
#     "name": "Amir",
#     "age": 22,
#     "language": "Python"
# }

# result = json.dumps(student, indent=4)
# print(result)

# ----

# book = {
#     "title": "Python Basic",
#     "author": "John",
#     "pages": 250
# }

# result = json.dumps(book, indent=4)
# print(result)

# ----

# person = {
#     "name": "John",
#     "age": 25,
#     "city": "Tehran"
# }

# result = json.dumps(person, sort_keys=True)
# print(result)

# ----

employee = {
    "name": "Amir",
    "department": "IR-AI",
    "skills": {
        "python": 90,
        "Django": 80
    }
}

result = json.dumps(employee, indent=4)
print(result)



