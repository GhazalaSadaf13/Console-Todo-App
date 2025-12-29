# Data Model: Task Entity

**Feature**: Phase I CLI Foundation
**Created**: 2025-12-29

## Task Entity

Represents a single todo item in the system.

```python
from dataclasses import dataclass
from typing import Optional

@dataclass
class Task:
    """Represents a single todo task."""
    id: int
    description: str
    completed: bool = False
```

### Field Definitions

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| `id` | `int` | > 0, unique within session | Unique identifier, assigned sequentially starting at 1 |
| `description` | `str` | non-empty, stripped | Task content, leading/trailing whitespace removed |
| `completed` | `bool` | default: False | Completion status; False = incomplete, True = complete |

### State Transitions

```
In-memory only - no persistent state transitions

[New Task] --add_task()--> [Task(completed=False)]
                         --toggle_task()--> [Task(completed=True)]
                         --toggle_task()--> [Task(completed=False)]
                         --update_task()--> [Task(new description)]
                         --delete_task()--> [Removed from list]
```

### Invariants

1. **Unique ID**: No two tasks in the list may have the same `id`
2. **Valid Description**: `description.strip()` must be non-empty
3. **Consistent State**: `completed` is always a boolean

### Factory Method

```python
class TaskService:
    def _create_task(self, description: str) -> Task:
        """Create a new task with next available ID."""
        task_id = self._next_id
        self._next_id += 1
        return Task(id=task_id, description=description.strip())
```

---

## Storage

**Type**: Python `List[Task]`

**Access Pattern**: Linear search by ID for operations (acceptable for <1000 tasks)

```python
class TaskService:
    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id: int = 1
```

---

## Usage Examples

### Creating a Task

```python
task = Task(id=1, description="Buy groceries", completed=False)
assert task.id == 1
assert task.description == "Buy groceries"
assert task.completed == False
```

### Toggling Completion

```python
task = Task(id=1, description="Buy groceries", completed=False)
task.completed = True
assert task.completed == True
```

### Updating Description

```python
task = Task(id=1, description="Buy groceries", completed=False)
task.description = "Buy organic groceries"
assert task.description == "Buy organic groceries"
```

---

## Testing Requirements

**Unit Tests** (`tests/unit/test_task.py`):

1. Task creation with valid data
2. Task creation rejects empty description
3. Task creation rejects whitespace-only description
4. Task equality (same id/description/completed = equal)
5. Task string representation includes id and description
