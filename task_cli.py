
import sys
import json
import os
from datetime import datetime

FILE_NAME = "tasks.json"


# Get current timestamp
def get_time():
    return datetime.now().isoformat(timespec="seconds")


# Load tasks from JSON
def load_tasks():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as file:
            json.dump([], file)
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Error: Unable to read tasks.json")
        sys.exit(1)


# Save tasks to JSON
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# Add a task
def add_task(description):
    tasks = load_tasks()

    new_id = max((task["id"] for task in tasks), default=0) + 1

    task = {
        "id": new_id,
        "description": description,
        "status": "todo",
        "createdAt": get_time(),
        "updatedAt": get_time()
    }

    tasks.append(task)
    save_tasks(tasks)

    print(f"Task added successfully (ID: {new_id})")


# Update a task
def update_task(task_id, description):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["description"] = description
            task["updatedAt"] = get_time()
            save_tasks(tasks)
            print("Task updated successfully.")
            return

    print("Task not found.")


# Delete a task
def delete_task(task_id):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print("Task deleted successfully.")
            return

    print("Task not found.")


# Change task status
def mark_task(task_id, status):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = status
            task["updatedAt"] = get_time()
            save_tasks(tasks)
            print(f"Task marked as {status}.")
            return

    print("Task not found.")


# List tasks
def list_tasks(status=None):
    tasks = load_tasks()

    if status:
        tasks = [task for task in tasks if task["status"] == status]

    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        print("--------------------------------")
        print(f"ID: {task['id']}")
        print(f"Description: {task['description']}")
        print(f"Status: {task['status']}")
        print(f"Created: {task['createdAt']}")
        print(f"Updated: {task['updatedAt']}")

    print("--------------------------------")


# Main CLI handler
def main():
    args = sys.argv[1:]

    if not args:
        print("Usage: python task_cli.py <command>")
        return

    command = args[0]

    if command == "add":
        if len(args) < 2 or not args[1].strip():
            print('Usage: python task_cli.py add "description"')
            return
        add_task(args[1])

    elif command == "update":
        if len(args) < 3:
            print('Usage: python task_cli.py update <id> "description"')
            return
        try:
            update_task(int(args[1]), args[2])
        except ValueError:
            print("Invalid task ID.")

    elif command == "delete":
        if len(args) != 2:
            print("Usage: python task_cli.py delete <id>")
            return
        try:
            delete_task(int(args[1]))
        except ValueError:
            print("Invalid task ID.")

    elif command == "mark-in-progress":
        if len(args) != 2:
            print("Usage: python task_cli.py mark-in-progress <id>")
            return
        try:
            mark_task(int(args[1]), "in-progress")
        except ValueError:
            print("Invalid task ID.")

    elif command == "mark-done":
        if len(args) != 2:
            print("Usage: python task_cli.py mark-done <id>")
            return
        try:
            mark_task(int(args[1]), "done")
        except ValueError:
            print("Invalid task ID.")

    elif command == "list":
        if len(args) == 1:
            list_tasks()
        elif len(args) == 2 and args[1] in ["done", "todo", "in-progress"]:
            list_tasks(args[1])
        else:
            print("Usage: python task_cli.py list [done|todo|in-progress]")

    else:
        print("Invalid command.")


if __name__ == "__main__":
    main()
