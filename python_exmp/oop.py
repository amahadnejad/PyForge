"""
    OOP Part 2
"""


# class Book:
#     def __init__(self, title, author):
#         self.title = title
#         self.author = author

    # def show_info(self):
    #     print(f"{self.title} by {self.author}")


# book = Book("Hobbit", 'Tolkein')
# book.show_info()

# ----

# class Employee:
#     company = "Microsoft"

    # def __init__(self, name):
    #     self.name = name


# e1 = Employee('Ali')
# e2 = Employee('Reza')
# print(f"{e1.name} at {e1.company}")
# print(f"{e2.name} at {e2.company}")

# ----

# class BankAccount:
#     def __init__(self, owner, balance):
#         self.owner = owner
#         self.balance = balance

    # def deposit(self, entry):
    #     self.balance += entry
    #     print("Balance Has Updated!")

    # def show_balance(self):
    #     print(f"{self.owner} Balance: {self.balance}")


# account = BankAccount("John", 1000)
# account.deposit(500)
# account.show_balance()

# ----

# class Student:
#     student_count = 0

    # def __init__(self, name):
    #     self.name = name
    #     Student.student_count += 1

    # @classmethod
    # def show_count(cls):
    #     print(cls.student_count)


# s1 = Student('Amir')
# s2 = Student('Ali')
# s3 = Student('Hadi')

# Student.show_count()

# ----

# class Calculator:
#     @staticmethod
#     def add(a, b):
#         return a + b


# print(Calculator.add(10, 20))

# ----

# class Person:
#     def __init__(self, name):
#         self.name = name

    # def introduce(self):
    #     print(f"Hi I Am {self.name}")


# class Student(Person):
#     def __init__(self, name, grade):
#         super().__init__(name)
#         self.grade = grade

    # def show_grade(self):
    #     print(f'{self.name}: {self.grade}')


# # s1 = Student("Ali", 20)
# # s1.introduce()
# s1.show_grade()

# ----

# class Animal:
#     def make_sound(self):
#         print("Animal Makes a Sound!")


# class Dog(Animal):
#     def make_sound(self):
#         print("Woof!")


# dog = Dog()
# dog.make_sound()

# ----

# class Person:
#     def introduce(self):
#         print("I Am a Person!")


# class Student(Person):
#     def introduce(self):
#         super().introduce()
#         print("I Am a Student!")


# st1 = Student()
# st1.introduce()

# ----

# class Vehicle:
#     def __init__(self, brand):
#         self.brand = brand


# class Car(Vehicle):
#     def __init__(self, brand, model):
#         super().__init__(brand)
#         self.model = model


# car = Car('MVM', 'X33')
# print(f"{car.brand} -> {car.model}")

# ----


# class Camera:
#     def take_photo(self):
#         print('Taking a Photo!')


# class Phone:
#     def make_call(self):
#         print("Making a Call!")


# class SmartPhone(Camera, Phone):
#     pass


# sp = SmartPhone()
# sp.make_call()
# sp.take_photo()

# ----

# class Bird:
#     def make_sound(self):
#         print("Tweet!")


# class Cow:
#     def make_sound(self):
#         print('Moo!')


# bird = Bird()
# bird.make_sound()

# cow = Cow()
# cow.make_sound()


# ----

# class Car:
#     def move(self):
#         print("Car Is Driving!")


# class Boat:
#     def move(self):
#         print("Boat Is Sailing!")


# class Plane:
#     def move(self):
#         print("Plane Is Flying!")


# def action(obj):
#     obj.move()


# c1 = Car()
# b1 = Boat()
# p1 = Plane()
# action(c1)
# action(b1)
# action(p1)


# ----

# class Shape:
#     def area(self):
#         pass


# class Rectangle(Shape):
#     def area(self):
#         length = 5
#         width = 3
#         return length * width


# r1 = Rectangle()
# print(r1.area())

# ----

# class Bird:
#     def fly(self):
#         print("Flying...")


# class Airplane:
#     def fly(self):
#         print("Flying...")


# def start_flying(obj):
#     obj.fly()


# start_flying(Bird())
# start_flying(Airplane())

# ----

# class Cpu:
#     def process(self):
#         print("CPU Is Processing!")


# class Computer:
#     def __init__(self):
#         self.cpu = Cpu()

    # def run(self):
    #     self.cpu.process()


# camputer = Computer()
# camputer.run()















