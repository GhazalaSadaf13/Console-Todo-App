"""Task service for managing todo tasks."""

from typing import List, Optional

from src.models.task import Task
from src.services.exceptions import TaskNotFoundError


class TaskService:
    """Service for managing tasks in memory.

    Provides CRUD operations for tasks with in-memory storage.
    Task IDs are assigned sequentially starting from 1.
    """

    def __init__(self) -> None:
        """Initialize an empty task list and ID counter."""
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, description: str) -> Task:
        """Add a new task with the given description.

        Args:
            description: The task description (will be stripped of whitespace).

        Returns:
            The newly created Task.

        Raises:
            ValueError: If the description is empty or whitespace only.
        """
        stripped = description.strip()
        if not stripped:
            raise ValueError("Description cannot be empty.")

        task = Task(id=self._next_id, description=stripped)
        self._next_id += 1
        self._tasks.append(task)
        return task

    def get_all_tasks(self) -> List[Task]:
        """Return all tasks.

        Returns:
            A copy of the tasks list.
        """
        return list(self._tasks)

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by its ID.

        Args:
            task_id: The ID of the task to find.

        Returns:
            The Task if found, None otherwise.
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, new_description: str) -> Task:
        """Update a task's description.

        Args:
            task_id: The ID of the task to update.
            new_description: The new description (will be stripped of whitespace).

        Returns:
            The updated Task.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
            ValueError: If the new description is empty or whitespace only.
        """
        task = self.get_task(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)

        stripped = new_description.strip()
        if not stripped:
            raise ValueError("Description cannot be empty.")

        task.description = stripped
        return task

    def delete_task(self, task_id: int) -> None:
        """Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        for index, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[index]
                return
        raise TaskNotFoundError(task_id)

    def toggle_task(self, task_id: int) -> Task:
        """Toggle a task's completion status.

        Args:
            task_id: The ID of the task to toggle.

        Returns:
            The updated Task.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        task = self.get_task(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)

        task.completed = not task.completed
        return task
