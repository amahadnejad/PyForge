"""
    Context Managers
"""

# with open("files/python.txt", 'w') as file:
#     file.write("I am Learning Python!")

# print(file.closed)

# ----

# with open('files/python.txt', 'r') as file:
#     content = file.read()
#     print(content)

# ----

# with open("files/first.txt", 'r') as file1, open("files/second.txt", 'r') as file2:
#     data1 = file1.read()
#     data2 = file2.read()
#     print(data1)
#     print(data2)

# ----

# with open("files/first.txt", 'r') as file1, open("files/second.txt", 'r') as file2:
#     data1 = file1.read()
#     data2 = file2.read()

# print(file1.closed)
# print(file2.closed)

# ----

# try:
#     with open("files/python.txt", 'r') as file:
#         print("Hi From The Block")
#         raise ValueError("Somthing Went Wrong!")

# except ValueError:
#     print("An Error Occurred!")

# print(file.closed)

# ----


# class MyContext:
#     def __enter__(self):
#         print("Welcome!")

    # def __exit__(self, exc_type, exc_val, exc_tb):
    #     print("Goodbye!")


# with MyContext():
#     print("I Am Learning Python!")

# ----

# class FileContext:
#     def __enter__(self):
#         return "File Opened!"

    # def __exit__(self, exc_type, exc_val, exc_tb):
    #     print("File Closed!")


# with FileContext() as status:
#     print(status)

# ----

# with open("files/learning.txt", 'w') as file:
#     file.write("I Love Python!")

# print("File Saved Successfully!")

# ----

# with open("files/learning.txt", 'r') as file:
#     content = file.read()

# print(content)

# ----

# try:
#     with open('files/unknown.txt', 'r') as file:
#         content = file.read()
#     print(content)

# except FileNotFoundError:
#     print("File Not Found!")

# ----


# class DatabaseConnection:
#     def __enter__(self):
#         print("Database Connected!")

    # def __exit__(self, exc_type, exc_val, exc_tb):
    #     print("Database DisConnected!")


# with DatabaseConnection():
#     print("Executing Query!")

# ----

# class TimerContext:
#     def __enter__(self):
#         print("Timer Started!")
#         return 10

    # def __exit__(self, exc_type, exc_val, exc_tb):
    #     print("Timer Finished!")


# with TimerContext() as second:
#     print(second)

# ----


# class FileManager:
#     def __enter__(self):
#         print("File Opened!")

    # def __exit__(self, exc_type, exc_val, exc_tb):
    #     print("File Closed!")


# with FileManager() as file:
#     print("Working With File!")

# ----

# class FileManager:
#     def __enter__(self):
#         print("File Opened!")

    # def __exit__(self, exc_type, exc_val, exc_tb):
    #     print("File Closed!")


# with FileManager() as file:
#     try:
#         print("Working With File!")
#         raise ValueError("Something Went Wrong!")

    # except ValueError:
    #     print("Error Handled!")


# ----

# class ErrorHandler:
#     def __enter__(self):
#         print("Entering...")
#         return self

    # def __exit__(self, exc_type, exc_val, exc_tb):
    #     print("Exiting...")
    #     return True


# with ErrorHandler():
#     print('Working!')
#     raise ZeroDivisionError("Cannot Divide By Zero!")

# print("Program Still Running")


# ----

class DatabaseManager:
    def __enter__(self):
        print("Database Connected!")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            print("Operation Successfull!")
        else:
            print("An Error Occurred!")
        print("Database Disconnected!")


with DatabaseManager():
    print("Working...")











