"""
    Review 3
"""

# class Engine:
#     def start(self):
#         print("Engine Started...")


# class Car:
#     def __init__(self):
#         self.engine = Engine()

    # def start_car(self):
    #     self.engine.start()

# car = Car()
# car.start_car()

# ----

import json

# with open('student.json', 'r') as file:
#     content = json.load(file)

# content['score'] = 18

# with open('student.json', 'w') as file:
    # json.dump(content, file, indent=4)

# print(content)

# ----

with open("student.json", 'r') as file:
    content = json.load(file)

with open('student.json', 'w') as file:
    content['city'] = "Berlin"
    json.dump(content, file, indent=4)

print(content)



