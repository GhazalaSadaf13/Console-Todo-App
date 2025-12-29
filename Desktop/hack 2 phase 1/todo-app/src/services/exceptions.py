"""Custom exceptions for the Task Service."""


class TaskNotFoundError(Exception):
    """Raised when a task with the given ID is not found."""

    def __init__(self, task_id: int):
        """Initialize with the task ID that was not found."""
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} not found.")
