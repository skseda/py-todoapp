import task
import task_manager

def main():
    manager = task_manager.TaskManager()
    manager.load_json_tasks()

    while True:
        print("\nTodo App")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Task Title: ")
            description = input("Task Description: ")
            due_date = input("Due Date (YYYY-MM-DD): ")
            new_task = task.Task(len(manager.tasks) + 1, title, description, due_date)
            manager.add_task(new_task)
        elif choice == "2":
            manager.view_tasks()
        elif choice == "3":
            task_number = int(input("Task Number to Complete: "))
            manager.complete_task(task_number)
        elif choice == "4":
            task_number = int(input("Task Number to Delete: "))
            manager.delete_task(task_number)
        elif choice == "5":
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()