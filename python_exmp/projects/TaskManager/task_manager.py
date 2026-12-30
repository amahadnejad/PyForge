import json

class Task:
    def __init__(self, title, description):
        self.title = title
        self.description = description
        self.completed = False

    def mark_completed(self):
        self.completed = True
        print(f"-> Task {self.title} Completed Successfully. \n")
        print('----')

    def mark_pending(self):
        self.completed = False
        print(f"-> Task {self.title} Marked As Pending! \n")
        print('----')

    def display_info(self):
        status = "Completed" if self.completed else "Pending"
        print(f"-> {self.title} : {self.description} -> {status} \n")
        print('----')

    def to_dict(self):
        return {
            'title': self.title,
            'description': self.description,
            'Completed': self.completed,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data['title'], data['description'])


def save_tasks(tasks, filename='tasks.json'):
    with open(filename, 'w') as file:
        data = [task.to_dict() for task in tasks]
        json.dump(data, file, indent=4)

def load_tasks(filename='tasks.json'):
    try:
        with open(filename, 'r') as file:
            return [Task.from_dict(item) for item in json.load(file)]
    except FileNotFoundError:
        return []

# Testing

task1 = Task('Learn Python', "Practice OOP")
task2 = Task("Learn Git", "Practice Git And GitHub")
task3 = Task("Learn Docker", "Learn About Containers")

task2.mark_completed()
task3.mark_completed()
task3.mark_pending()

tasks = [task1, task2, task3]

task4 = Task('Learn Django', "Learn DRF")
tasks.append(task4)

save_tasks(tasks)
loaded_tasks = load_tasks()

for task in tasks:
        task.display_info()



