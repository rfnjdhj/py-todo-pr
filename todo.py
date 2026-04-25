import json
import sys
import os

DATA_FILE = "tasks.json"

def load_tasks():
    """Load tasks from JSON file, create file if it doesn't exist."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError):
        return []

def save_tasks(tasks):
    """Save tasks to JSON file."""
    try:
        with open(DATA_FILE, "w") as file:
            json.dump(tasks, file, indent=4)
        return True
    except IOError:
        print("Error: Unable to save tasks to file.")
        return False

def get_next_id(tasks):
    """Get the next available task ID."""
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1

def add_task(task_content):
    """Add a new task."""
    if not task_content.strip():
        print("Error: Task content cannot be empty.")
        return False
    
    tasks = load_tasks()
    new_task = {
        "task": task_content,
        "done": False,
        "id": get_next_id(tasks)
    }
    tasks.append(new_task)
    
    if save_tasks(tasks):
        print(f"Task added successfully. ID: {new_task['id']}")
        return True
    return False

def list_tasks():
    """List all tasks in a table format."""
    tasks = load_tasks()
    
    if not tasks:
        print("No tasks found.")
        return
    
    try:
        from tabulate import tabulate
        table_data = []
        for task in tasks:
            status = "Done" if task["done"] else "Pending"
            table_data.append([task["id"], task["task"], status])
        
        headers = ["ID", "Task", "Status"]
        print(tabulate(table_data, headers, tablefmt="grid"))
    except ImportError:
        print("ID | Task | Status")
        print("---|------|-------")
        for task in tasks:
            status = "Done" if task["done"] else "Pending"
            print(f"{task['id']} | {task['task']} | {status}")
        print("\nTip: Install 'tabulate' for better formatting: pip install tabulate")

def mark_done(task_id):
    """Mark a task as done by ID."""
    try:
        task_id = int(task_id)
    except ValueError:
        print(f"Error: Invalid task ID '{task_id}'. Please provide a numeric ID.")
        return False
    
    tasks = load_tasks()
    task_found = False
    
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            task_found = True
            break
    
    if not task_found:
        print(f"Error: Task with ID {task_id} not found.")
        return False
    
    if save_tasks(tasks):
        print(f"Task {task_id} marked as done.")
        return True
    return False

def show_usage():
    """Show command usage information."""
    print("Usage:")
    print("  python todo.py add \"任务内容\"  - Add a new task")
    print("  python todo.py list               - List all tasks")
    print("  python todo.py done 任务ID        - Mark a task as done")
    print("\nExamples:")
    print("  python todo.py add \"Learn Python\"")
    print("  python todo.py list")
    print("  python todo.py done 1")

def main():
    """Main function to handle command line arguments."""
    if len(sys.argv) < 2:
        show_usage()
        sys.exit(1)
    
    command = sys.argv[1].lower()
    
    if command == "add":
        if len(sys.argv) < 3:
            print("Error: Please provide task content.")
            print("Usage: python todo.py add \"任务内容\"")
            sys.exit(1)
        task_content = " ".join(sys.argv[2:])
        add_task(task_content)
    
    elif command == "list":
        list_tasks()
    
    elif command == "done":
        if len(sys.argv) < 3:
            print("Error: Please provide task ID.")
            print("Usage: python todo.py done 任务ID")
            sys.exit(1)
        task_id = sys.argv[2]
        mark_done(task_id)
    
    else:
        print(f"Error: Unknown command '{command}'.")
        show_usage()
        sys.exit(1)

if __name__ == "__main__":
    main()
