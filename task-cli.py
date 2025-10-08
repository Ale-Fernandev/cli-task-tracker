import argparse

class Task:
    def __init__(self, id, description, status, createdAt, updatedAt):
        self.id = id
        self.description = description
        self.status = status
        self.createdAt = createdAt
        self.updatedAt = updatedAt
    

def main():
    parser = argparse.ArgumentParser()
    
    parser.add_argument("add", help="Add a task to your list of tasks")
    
    parser.add_argument("update", help="Update a task in your list of tasks")
    
    parser.add_argument("del", help="Delete a task from your list of tasks")
    
    parser.add_argument("mark", help="Mark a task as either in-progress or done")
    
    parser.add_argument("list", help="List all tasks by status, list done / list todo / list in-progress")
    
    args = parser.parse_args()


if __name__ == "__main__":
    main()