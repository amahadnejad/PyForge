class Task:
    def __init__(self, title, description):
        self.title = title
        self.description = description
        self.completed = False

    def mark_completed(self):
        self.completed = True
        print(f"Task {self.title} Completed Successfully.")

task = Task('Learn Python', "Practice OOP")
print(f"{task.title} : {task.description} -> {task.completed}")
task.mark_completed()
print(f"{task.title} : {task.description} -> {task.completed}")