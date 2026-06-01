import json
import os

FILE_NAME = "tasks.json"

# Load tasks from file
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save tasks to file
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

# Add task
def add_task(tasks):
    task_name = input("Enter task: ")
    tasks.append({"task": task_name, "status": "Pending"})
    save_tasks(tasks)
    print("✅ Task added successfully!")

# View tasks
def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    print("\n------ TASK LIST ------")
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task['task']} [{task['status']}]")

# Update task
def update_task(tasks):
    view_tasks(tasks)

    try:
        task_num = int(input("Enter task number to update: "))
        new_task = input("Enter new task name: ")

        tasks[task_num - 1]["task"] = new_task
        save_tasks(tasks)

        print("✅ Task updated successfully!")

    except:
        print("❌ Invalid task number.")

# Delete task
def delete_task(tasks):
    view_tasks(tasks)

    try:
        task_num = int(input("Enter task number to delete: "))

        deleted = tasks.pop(task_num - 1)
        save_tasks(tasks)

        print(f"🗑️ '{deleted['task']}' deleted!")

    except:
        print("❌ Invalid task number.")

# Mark complete
def mark_complete(tasks):
    view_tasks(tasks)

    try:
        task_num = int(input("Enter task number to mark complete: "))

        tasks[task_num - 1]["status"] = "Completed"
        save_tasks(tasks)

        print("✅ Task marked as completed!")

    except:
        print("❌ Invalid task number.")

# Statistics
def show_statistics(tasks):
    total = len(tasks)
    completed = sum(1 for task in tasks if task["status"] == "Completed")
    pending = total - completed

    print("\n------ TASK STATISTICS ------")
    print("Total Tasks:", total)
    print("Completed Tasks:", completed)
    print("Pending Tasks:", pending)

# Main program
def main():
    tasks = load_tasks()

    while True:
        print("\n" + "=" * 35)
        print("        TO-DO LIST APP")
        print("=" * 35)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Task Statistics")
        print("7. Exit")
        print("=" * 35)

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            update_task(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            mark_complete(tasks)

        elif choice == "6":
            show_statistics(tasks)

        elif choice == "7":
            print("👋 Thank you for using To-Do List App!")
            break

        else:
            print("❌ Invalid choice! Try again.")

if __name__ == "__main__":
    main()