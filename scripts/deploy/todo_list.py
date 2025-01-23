import json
import datetime

# The file where to-do items are saved
TODO_FILE = "todo_list.json"

def load_todos():
    """
    Load the to-do list from the JSON file.
    Returns an empty list if the file does not exist.
    """
    try:
        with open(TODO_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_todos(todos):
    """
    Save the to-do list to the JSON file.
    """
    with open(TODO_FILE, "w") as file:
        json.dump(todos, file, indent=4)

def add_task(description, due_date, priority):
    """
    Add a new task to the to-do list.
    """
    todos = load_todos()
    task = {
        "description": description,
        "due_date": due_date,
        "priority": priority,
        "created_at": datetime.datetime.now().isoformat()
    }
    todos.append(task)
    save_todos(todos)
    print("Task added!")

def list_tasks():
    """
    List all tasks in the to-do list.
    """
    todos = load_todos()
    for idx, task in enumerate(todos):
        print(f"{idx + 1}. {task['description']} (Due: {task['due_date']}, Priority: {task['priority']})")

def main():
    """
    Main function to run the to-do list manager.
    """
    while True:
        print("\n1. Add Task")
        print("2. List Tasks")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")
            priority = input("Enter priority (A, B, C, etc.): ")
            add_task(description, due_date, priority)
        elif choice == '2':
            list_tasks()
        elif choice == '3':
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
