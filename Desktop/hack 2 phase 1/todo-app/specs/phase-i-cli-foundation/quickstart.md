# Quickstart: Todo CLI

**Phase**: I | **Prerequisites**: Python 3.11+

## Installation

```bash
# Clone and setup
git checkout phase-i-cli-foundation

# Install dependencies (if any - Phase I has none)
pip install -r requirements.txt
```

## Running the App

```bash
python -m src.cli.app
# Or simply:
python src/cli/app.py
```

## User Guide

### Main Menu

```
=== Todo App ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Completion
6. Exit

Enter choice:
```

### Adding a Task

1. Select `1` (Add Task)
2. Enter task description when prompted
3. Task is added with ID 1
4. Returns to main menu

```
Enter choice: 1
Enter task description: Buy groceries
Task added! (ID: 1)
```

### Viewing Tasks

1. Select `2` (View Tasks)
2. All tasks are displayed with ID, status, and description

```
Enter choice: 2

Tasks:
[ ] 1: Buy groceries
[ ] 2: Walk the dog
[X] 3: Finish report
```

### Updating a Task

1. Select `3` (Update Task)
2. Enter task ID to update
3. Enter new description
4. Task is updated

```
Enter choice: 3
Enter task ID: 1
Enter new description: Buy groceries and milk
Task updated!
```

### Deleting a Task

1. Select `4` (Delete Task)
2. Enter task ID to delete
3. Task is removed from the list

```
Enter choice: 4
Enter task ID: 1
Task deleted!
```

### Toggling Completion

1. Select `5` (Toggle Completion)
2. Enter task ID to toggle
3. Task status changes (incomplete <-> complete)

```
Enter choice: 5
Enter task ID: 1
Task marked complete!
```

### Exiting

1. Select `6` (Exit)
2. Application closes
3. **All data is lost** (no persistence in Phase I)

## Error Messages

| Situation | Message |
|-----------|---------|
| Invalid menu choice | "Invalid choice. Please enter a number 1-6." |
| Empty description | "Description cannot be empty." |
| Task not found | "Task not found. Please check the ID and try again." |
| Empty task list (View) | "No tasks yet. Add a task to get started." |
| Empty task list (Update/Delete/Toggle) | "No tasks available. Add a task first." |

## Testing

```bash
# Run all tests
pytest tests/ -v

# Run unit tests only
pytest tests/unit/ -v

# Run with coverage
pytest tests/ --cov=src --cov-report=term-missing
```

## Troubleshooting

**Python version too old:**
```
$ python --version
Python 3.11+ required
```

**Module not found:**
Ensure you're running from the project root directory.

---

**Note**: Phase I has no persistence. All data is lost when the application exits.
