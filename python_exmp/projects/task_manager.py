class Task:
    def __init__(self, title, description):
        self.title = title
        self.description = description
        self.completed = False

    def mark_completed(self):
        self.completed = True
        print(f"Task {self.title} Completed Successfully.")

    def mark_pending(self):
        self.completed = False
        print(f"Task {self.title} Marked As Pending!")


task = Task('Learn Python', "Practice OOP")
print(f"{task.title} : {task.description} -> {task.completed} \n ")

task.mark_completed()
print(f"{task.title} : {task.description} -> {task.completed} \n")

task.mark_pending()
print(f"{task.title} : {task.description} -> {task.completed}")