class Task:
    def __init__(self, title, description):
        self.title = title
        self.description = description
        self.completed = False

task = Task('Learn Python', "Practice OOP")
print(task.title)
print(task.description)
print(task.completed)