class Task:
    def __init__(self, title, description):
        self.title = title
        self.description = description
        self.completed = False

    def mark_completed(self):
        self.completed = True
        print(f"Task {self.title} Completed Successfully. \n")

    def mark_pending(self):
        self.completed = False
        print(f"Task {self.title} Marked As Pending! \n")

    def display_info(self):
        status = "Completed" if self.completed else "Pending"
        print(f"{self.title} : {self.description} -> {status} \n")


task1 = Task('Learn Python', "Practice OOP")
task2 = Task("Learn Git", "Practice Git And GitHub")
task3 = Task("Learn Docker", "Learn About Containers")

task2.mark_completed()
task3.mark_completed()
task3.mark_pending()

tasks = [task1, task2, task3]

task4 = Task('Learn Django', "Learn DRF")
tasks.append(task4)

for task in tasks:
        task.display_info()



