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

# employee = {
#     "name": "Amir",
#     "department": "IR-AI",
#     "skills": {
#         "python": 90,
#         "Django": 80
#     }
# }

# result = json.dumps(employee, indent=4)
# print(result)

# ----

# students = {
#     "student1": {
#         "name": "Ali",
#         "age": 20,
#         "score": 50 },
#
#     "student2": {
#         "name": "Amir",
#         "age": 25,
#         "score": 70},
#
#     "student3": {
#             "name": "Reza",
#             "age": 36,
#             "score": 92},
# }
#
# result = json.dumps(students, indent=4)
# data = json.loads(result)
# print(data)
# print(type(data))
# print(data['student2']['name'])

# ----

# products = [
#     {
#         "name": "Mouse",
#         "price": 20,
#         "brand": "HP"
#     },
#     {
#         "name": "Keyboard",
#         "price": 35,
#         "brand": "Razor"
#     },
#     {
#         "name": "RAM",
#         "price": 120,
#         "brand": "Acer"
#     }
# ]

# result = json.dumps(products)
# print(result)
# data = json.loads(result)
# product = data[1]['price']
# print(product)

# ----

# user = {
#     "name": "Laptop",
#     "price": 1200,
# }
# data = json.dumps(user)
# print(data)
# print(type(data))

# ----

# student = '{"name" : "Amir", "age": 25, "city": "Tehran"}'
# student_dict  = json.loads(student)

# print(student_dict)
# print(type(student_dict))

# print(f"Name: {student_dict['name']}")
# print(f"Age: {student_dict['age']}")
# print(f"City: {student_dict['city']}")

# ----

product = {"name": "HP", "price": 1400, "category": "Monitor"}
with open("product.json", "w") as file:
    json.dump(product, file, indent=4)

print("File Has Been Created")

with open("product.json", "r") as file:
    result = json.load(file)
    print(result)





