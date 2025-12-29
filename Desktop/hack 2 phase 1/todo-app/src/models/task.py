"""Task entity representing a single todo item."""

from dataclasses import dataclass


@dataclass
class Task:
    """Represents a single todo task.

    Attributes:
        id: Unique identifier for the task, assigned sequentially starting at 1.
        description: The task description, must be non-empty.
        completed: Whether the task is complete, defaults to False.
    """

    id: int
    description: str
    completed: bool = False

    def __repr__(self) -> str:
        """Return a string representation of the task."""
        status = "[X]" if self.completed else "[ ]"
        return f"{status} {self.id}. {self.description}"
