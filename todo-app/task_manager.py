import task
import json

class TaskManager:
    def __init__(self):
        self.tasks = []
    
    def add_task(self, task):
        self.tasks.append(task)
        self.save_tasks()

    def view_tasks(self):
        self.load_tasks()
        for index, task in enumerate(self.tasks, start=1):
            print(f"{index}. ", end="")
            task.display()

    def complete_task(self, task_number):
        self.tasks[task_number - 1].status = "Completed"

    def delete_task(self, task_number):
        del self.tasks[task_number - 1]

    def save_tasks(self):
        data = [task.to_dict() for task in self.tasks]

        with open("todo-app/tasks.json", "r+") as file:
            task_data = json.load(file)
            task_data.extend(data)
            file.seek(0)
            json.dump(task_data, file, indent=4)

    def load_tasks(self):
        try:
            with open("todo-app/tasks.json", "r") as file:
                data = json.load(file)

                self.tasks = []
                for item in data:
                    task_obj = task.Task(
                        item["title"],
                        item["description"],
                        item["due_date"]
                    )
                    task_obj.status = item["status"]
                    self.tasks.append(task_obj)

        except FileNotFoundError:
            pass