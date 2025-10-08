import argparse
import json
from pathlib import Path
from datetime import datetime


"""
Don't need to use a class as classes don't work directly with JSON but dictionaries do, since this is a small project 
we will not use a class but rather a dictionary that instantiates a task

class Task:
    def __init__(self, id, description, status, createdAt, updatedAt):
        self.id = id
        self.description = description
        self.status = status
        self.createdAt = createdAt
        self.updatedAt = updatedAt

"""

def add_task(description): # Logic to read/write JSON
    
    path = Path("tasks.json")

    if not path.exists():
        path.write_text("[]")
    
    with path.open("r") as f:
        tasks = json.load(f)
    
    task_id = tasks[-1]["id"] + 1 if tasks else 1

    new_task = {
        "id": task_id,
        "description": description,
        "status": "todo",
        "createdAt": datetime.now().isoformat(),
        "updatedAt": datetime.now().isoformat()
    }

    tasks.append(new_task)

    with path.open("w") as f:
        json.dump(tasks, f, indent=4)

    print(f"{description} has been succesfully added as a task!")


def update_task(args): # Modifies a task
    
    path = Path("tasks.json")

    if not path.exists():
        print("Error: There are no tasks to update")
        return
    
    with path.open("r") as f:
        tasks = json.load(f)

    task_id = int(args[0])
    updated = False

    for task in tasks:
        if task["id"] == task_id:
            task["description"] = " ".join(args[1:])
            task["updatedAt"] = datetime.now().isoformat()
            updated = True
            break
    
    if not updated:
        print(f"Error: task with ID {task_id} not found.")
        return

    with path.open("w") as f:
        json.dump(tasks, f, indent=4)
    
    print(f"Task {task_id} updated successfully!")


def del_task(id): # Removes a task
    
    path = Path("tasks.json")

    if not path.exists():
        print("Error: There are no tasks to delete")
        return
    
    with path.open("r") as f:
        tasks = json.load(f)

    task_id = int(id[0])
    deleted = False

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            deleted = True
            break
    
    if not deleted:
        print(f"Error: Task with ID {task_id} not found.")
        return

    with path.open("w") as f:
        json.dump(tasks, f, indent=4)
    
    print(f"Task {task_id} has been deleted successfully.")

 

def mark_task(command, id): # Marks a task as done or in-progress with default being `todo`
    
    path = Path("tasks.json")

    if not path.exists():
        print("Error: There are no tasks to be marked")
        return

    task_id = int(id[0])

    with path.open("r") as f:
        tasks = json.load(f)
    
    if command == "mark-done":
        updated_status = "done"
    
    elif command == "mark-in-progress":
        updated_status = "in-progress"
    
    else:
        print("Error: Invalid command")
        return
    
    found = False

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = updated_status
            task["updatedAt"] = datetime.now().isoformat()
            found = True
            break
    
    if not found:
        print(f"Error: Tasks with ID {task_id} was not found")

    with path.open("w") as f:
        json.dump(tasks, f, indent=4)
        
    print(f"Task {task_id} has been updated to be {updated_status}")


def list_tasks(filter_data): # Reads and prints all tasks
    
    path = Path("tasks.json")

    if not path.exists():
        print("Error: There are no tasks to list")
        return
    
    with path.open("r") as f:
        tasks = json.load(f)
    
    status_filter = filter_data[0] if filter_data else None

    if status_filter not in ["todo", "done", "in-progress"]:
        print(f"Invalid status filter '{status_filter}'. Showing all tasks instead.")
        status_filter = None

    for task in tasks:
        if not status_filter or task["status"] == status_filter:
            print(f"[{task['status']}] {task['id']}: {task['description']}")






def main():
    
    parser = argparse.ArgumentParser(description=
"""

    Task Tracker CLI

    Commands:
        add "Buy Milk"      Add a new task (Provide a description of the task with " ")
        del 1               Delete task with ID 1 (Provide ID of task you want to delete)
        update 1 "Buy eggs" Update task with ID 1 (Provide ID of task + change in " ")
        mark-done 1         Mark task with ID 1 as done
        mark-in-progress    Mark task with ID 1 as in-progress
        list                List all tasks
        list done           List all done tasks
        list todo           List only tasks that need to be done
        list in-progress    List only tasks that are in-progress   

""",
    formatter_class=argparse.RawTextHelpFormatter
)
    
    
    parser.add_argument("command", choices=["add", "update", "del", "mark-in-progress", "mark-done", "list"], help="Which action to perform")
    parser.add_argument("data", nargs="*", help="Additional information to the command." )
    
    args = parser.parse_args()

    
    if args.command == "add":
        
        if not args.data:
            print("Error: You must provide a task description")
        else:
            description = " ".join(args.data)
            add_task(description)
    
    elif args.command == "update":
        if not args.data:
            print("Error: You must provide the task's ID followed by the new description")
        else:
            update_task(args.data)
        
    elif args.command == "del":
        if not args.data:
            print("Error: You must provide the ID of the task you want to delete")
        else:
            del_task(args.data)
    
    elif args.command in ["mark-done", "mark-in-progress"]:
        if not args.data:
            print("Error: You must provide the ID of the tasks you wish to mark.")
        else:
            mark_task(args.command, args.data)

    elif args.command == "list":
        list_tasks(args.data)



if __name__ == "__main__":
    main()