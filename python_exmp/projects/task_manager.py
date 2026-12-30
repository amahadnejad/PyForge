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

    def display_info(self):
        status = "Completed" if self.completed else "Pending"
        print(f"{task.title} : {task.description} -> {status} \n")


task = Task('Learn Python', "Practice OOP")
task.display_info()

task.mark_completed()
task.display_info()

task.mark_pending()
task.display_info()