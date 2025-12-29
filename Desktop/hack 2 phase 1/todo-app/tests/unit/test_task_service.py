"""Unit tests for the TaskService."""

import pytest

from src.models.task import Task
from src.services.exceptions import TaskNotFoundError
from src.services.task_service import TaskService


class TestTaskServiceInitialization:
    """Tests for TaskService initialization."""

    def test_initialization_creates_empty_list(self) -> None:
        """Test that initialization creates an empty task list."""
        service = TaskService()

        assert service.get_all_tasks() == []

    def test_initialization_starts_id_counter_at_one(self) -> None:
        """Test that ID counter starts at 1."""
        service = TaskService()

        task = service.add_task("First task")
        assert task.id == 1


class TestAddTask:
    """Tests for the add_task method."""

    def test_add_task_creates_task_with_correct_id(self) -> None:
        """Test that add_task returns a task with correct ID."""
        service = TaskService()

        task = service.add_task("Buy groceries")

        assert task.id == 1
        assert task.description == "Buy groceries"
        assert task.completed is False

    def test_add_task_increments_id_counter(self) -> None:
        """Test that ID counter increments correctly."""
        service = TaskService()

        task1 = service.add_task("First task")
        task2 = service.add_task("Second task")
        task3 = service.add_task("Third task")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_add_task_rejects_empty_description(self) -> None:
        """Test that add_task raises ValueError for empty description."""
        service = TaskService()

        with pytest.raises(ValueError, match="Description cannot be empty"):
            service.add_task("")

    def test_add_task_rejects_whitespace_only(self) -> None:
        """Test that add_task rejects whitespace-only descriptions."""
        service = TaskService()

        with pytest.raises(ValueError, match="Description cannot be empty"):
            service.add_task("   ")

    def test_add_task_strips_whitespace(self) -> None:
        """Test that add_task strips leading/trailing whitespace."""
        service = TaskService()

        task = service.add_task("  Buy groceries  ")

        assert task.description == "Buy groceries"


class TestGetAllTasks:
    """Tests for the get_all_tasks method."""

    def test_get_all_tasks_returns_empty_list_when_no_tasks(self) -> None:
        """Test that get_all_tasks returns empty list initially."""
        service = TaskService()

        assert service.get_all_tasks() == []

    def test_get_all_tasks_returns_all_tasks_in_order(self) -> None:
        """Test that get_all_tasks returns all tasks in insertion order."""
        service = TaskService()

        task1 = service.add_task("First task")
        task2 = service.add_task("Second task")
        task3 = service.add_task("Third task")

        tasks = service.get_all_tasks()

        assert len(tasks) == 3
        assert tasks[0].id == 1
        assert tasks[1].id == 2
        assert tasks[2].id == 3

    def test_get_all_tasks_returns_copy(self) -> None:
        """Test that get_all_tasks returns a copy, not the original list."""
        service = TaskService()
        service.add_task("First task")

        tasks = service.get_all_tasks()
        tasks.append(Task(999, "Should not affect original"))

        original_tasks = service.get_all_tasks()
        assert len(original_tasks) == 1


class TestGetTask:
    """Tests for the get_task method."""

    def test_get_task_returns_task_when_found(self) -> None:
        """Test that get_task returns the task when it exists."""
        service = TaskService()
        service.add_task("Buy groceries")

        task = service.get_task(1)

        assert task is not None
        assert task.description == "Buy groceries"

    def test_get_task_returns_none_when_not_found(self) -> None:
        """Test that get_task returns None when task doesn't exist."""
        service = TaskService()

        task = service.get_task(999)

        assert task is None


class TestUpdateTask:
    """Tests for the update_task method."""

    def test_update_task_changes_description(self) -> None:
        """Test that update_task changes the task description."""
        service = TaskService()
        service.add_task("Buy groceries")

        task = service.update_task(1, "Buy organic groceries")

        assert task.description == "Buy organic groceries"

    def test_update_task_raises_for_nonexistent_task(self) -> None:
        """Test that update_task raises TaskNotFoundError for invalid ID."""
        service = TaskService()

        with pytest.raises(TaskNotFoundError):
            service.update_task(999, "New description")

    def test_update_task_rejects_empty_description(self) -> None:
        """Test that update_task rejects empty descriptions."""
        service = TaskService()
        service.add_task("Buy groceries")

        with pytest.raises(ValueError, match="Description cannot be empty"):
            service.update_task(1, "")

    def test_update_task_strips_whitespace(self) -> None:
        """Test that update_task strips whitespace from description."""
        service = TaskService()
        service.add_task("Buy groceries")

        task = service.update_task(1, "  Buy organic groceries  ")

        assert task.description == "Buy organic groceries"


class TestDeleteTask:
    """Tests for the delete_task method."""

    def test_delete_task_removes_task(self) -> None:
        """Test that delete_task removes the task from the list."""
        service = TaskService()
        service.add_task("Buy groceries")

        service.delete_task(1)

        assert service.get_all_tasks() == []

    def test_delete_task_raises_for_nonexistent_task(self) -> None:
        """Test that delete_task raises TaskNotFoundError for invalid ID."""
        service = TaskService()

        with pytest.raises(TaskNotFoundError):
            service.delete_task(999)

    def test_delete_task_preserves_other_tasks(self) -> None:
        """Test that deleting a task doesn't affect other tasks."""
        service = TaskService()
        service.add_task("First task")
        service.add_task("Second task")
        service.add_task("Third task")

        service.delete_task(2)

        tasks = service.get_all_tasks()
        assert len(tasks) == 2
        assert tasks[0].id == 1
        assert tasks[1].id == 3


class TestToggleTask:
    """Tests for the toggle_task method."""

    def test_toggle_task_changes_incomplete_to_complete(self) -> None:
        """Test that toggle_task changes incomplete to complete."""
        service = TaskService()
        service.add_task("Buy groceries")

        task = service.toggle_task(1)

        assert task.completed is True

    def test_toggle_task_changes_complete_to_incomplete(self) -> None:
        """Test that toggle_task changes complete to incomplete."""
        service = TaskService()
        task = service.add_task("Buy groceries")
        task.completed = True

        toggled_task = service.toggle_task(1)

        assert toggled_task.completed is False

    def test_toggle_task_raises_for_nonexistent_task(self) -> None:
        """Test that toggle_task raises TaskNotFoundError for invalid ID."""
        service = TaskService()

        with pytest.raises(TaskNotFoundError):
            service.toggle_task(999)
