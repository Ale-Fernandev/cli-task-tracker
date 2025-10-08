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


def update_task(): # Modifies a task
    pass

def del_task(): # Removes a task
    pass

def mark_task(): # Marks a task as done or in-progress with default being `todo`
    pass

def list_tasks(): # Reads and prints all tasks
    pass



def main():
    
    parser = argparse.ArgumentParser(description="""
Task Tracker CLI

Commands:
    add "Buy Milk"      Add a new task
    del 1               Delete task with ID 1
    update 1 "Buy eggs" Update task with ID 1
    mark 1 done         Mark task with ID 1 as done
    list                List all tasks
    list done           List all done tasks
    list todo           List only tasks that need to be done
    list in-progress    List only tasks that are in-progress        
""",
    formatter_class=argparse.RawTextHelpFormatter
)
    
    
    parser.add_argument("command", choices=["add", "update", "del", "mark", "list"], help="Which action to perform")
    parser.add_argument("data", nargs="?", help="Additional information to the command." )
    
    args = parser.parse_args()

    
    if args.command == "add":
        
        if not args.data:
            print("Error: You must provide a task description")
        else:
            add_task(args.data)



if __name__ == "__main__":
    main()