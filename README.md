# Task Tracker CLI

A simple command-line task tracker written in Python.  
Tasks are stored in a `tasks.json` file, and you can **add, update, delete, mark, and list tasks** from the terminal.

---

## Features

- **Add tasks** with a description.                                                   -> python task-cli.py add "Buy eggs"
- **Update tasks** by ID.                                                             -> python task-cli.py update [id] "Buy milk"
- **Delete tasks** by ID.                                                             -> python task-cli.py del [id]
- **Mark tasks** as `done` or `in-progress`.                                          -> python task-cli.py mark-done // mark-in-progress [id] 
- **List tasks**, optionally filtered by status (`todo`, `done`, `in-progress`).      -> python task-cli.py list // list done // list in-progress
- Tasks are automatically timestamped with creation and last update time.

---

## Requirements

- Python 3.x
- No external dependencies (uses only standard Python libraries)

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/your-repo.git
cd your-repo
```

## Notes

The first time you run a command, a 'tasks.json' file will be automatically created in the same folder.
All tasks are stored in JSON format

```JSON
[
    {
        "id": 1,
        "description": "Go to Walmart",
        "status": "todo",
        "createdAt": "2025-10-08T13:54:43.584213",
        "updatedAt": "2025-10-08T13:54:43.584213"
    }
]
```

Project created by **Alejandro Fernandez** as practice for back-end-roadmap : https://roadmap.sh/projects/task-tracker
