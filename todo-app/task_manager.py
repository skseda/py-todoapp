import task
import json

class TaskManager:
    def __init__(self):
        self.tasks = []
    
    def add_task(self, task):
        self.tasks.append(task)
        self.save_json_tasks()

    def view_tasks(self):
        #self.load_tasks()
        for index, task in enumerate(self.tasks, start=1):
            print(f"{index}. ", end="")
            task.display()

    def complete_task(self, task_number):
        if 1 <= task_number <= len(self.tasks):
            self.tasks[task_number - 1].status = "Completed"
            self.update_json_tasks()
        else:
            print("Invalid Task Number. Please try again.")

    def delete_task(self, task_number):
        self.tasks[task_number - 1].status = "Deleted"
        self.delete_json_task()

    def save_json_tasks(self):
        data = [task.to_dict() for task in self.tasks]

        with open("todo-app/tasks.json", "r+") as file:
            task_data = json.load(file)
            task_data.extend(data)
            file.seek(0)
            json.dump(task_data, file, indent=4)

    def update_json_tasks(self):
        updated_tasks = [task.to_dict() for task in self.tasks if task.status == "Completed"]

        with open("todo-app/tasks.json", "r") as file:
            tasks = json.load(file)

        # Build a lookup for updated task statuses to avoid nested loops
        updated_tasks_lookup = {u["id"]: u["status"] for u in updated_tasks}

        # Update only tasks that are not already completed and that exist in the
        # updated tasks lookup.
        for task in tasks:
            if task.get("status") != "Completed":
                task_id = task.get("id")
                if task_id in updated_tasks_lookup:
                    task["status"] = updated_tasks_lookup[task_id]

        with open("todo-app/tasks.json", "w") as file:
            json.dump(tasks, file, indent=4)

    def load_json_tasks(self):
        try:
            with open("todo-app/tasks.json", "r") as file:
                data = json.load(file)

                self.tasks = []
                for item in data:
                    if item.get("status") != "Deleted":
                        task_obj = task.Task(
                            item["id"],
                            item["title"],
                            item["description"],
                            item["due_date"]
                        )
                        task_obj.status = item.get("status")
                        self.tasks.append(task_obj)

        except FileNotFoundError:
            pass

    def delete_json_task(self):
        deleted_task = [task.to_dict() for task in self.tasks if task.status == "Deleted"]
        with open("todo-app/tasks.json", "r") as file:
            tasks = json.load(file)

        # Build a lookup for updated task statuses to avoid nested loops
        deleted_task_lookup = {u["id"]: u["status"] for u in deleted_task}

        # Update only tasks that are not already completed and that exist in the
        # updated tasks lookup.
        for task in tasks:
            if task.get("status") != "Deleted":
                task_id = task.get("id")
                if task_id in deleted_task_lookup:
                    task["status"] = deleted_task_lookup[task_id]

        with open("todo-app/tasks.json", "w") as file:
            json.dump(tasks, file, indent=4)