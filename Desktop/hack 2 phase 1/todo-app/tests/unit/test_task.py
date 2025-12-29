"""Unit tests for the Task model."""

import pytest

from src.models.task import Task


class TestTaskCreation:
    """Tests for Task creation."""

    def test_task_creation_with_valid_data(self) -> None:
        """Test creating a task with valid data."""
        task = Task(id=1, description="Buy groceries", completed=False)

        assert task.id == 1
        assert task.description == "Buy groceries"
        assert task.completed is False

    def test_task_creation_with_default_completed(self) -> None:
        """Test that completed defaults to False."""
        task = Task(id=1, description="Buy groceries")

        assert task.completed is False

    def test_task_completed_can_be_set(self) -> None:
        """Test that completed status can be modified."""
        task = Task(id=1, description="Buy groceries", completed=False)
        task.completed = True

        assert task.completed is True


class TestTaskEquality:
    """Tests for Task equality."""

    def test_tasks_with_same_data_are_equal(self) -> None:
        """Test that tasks with identical data are equal."""
        task1 = Task(id=1, description="Buy groceries", completed=False)
        task2 = Task(id=1, description="Buy groceries", completed=False)

        assert task1 == task2

    def test_tasks_with_different_ids_are_not_equal(self) -> None:
        """Test that tasks with different IDs are not equal."""
        task1 = Task(id=1, description="Buy groceries")
        task2 = Task(id=2, description="Buy groceries")

        assert task1 != task2

    def test_tasks_with_different_descriptions_are_not_equal(self) -> None:
        """Test that tasks with different descriptions are not equal."""
        task1 = Task(id=1, description="Buy groceries")
        task2 = Task(id=1, description="Walk the dog")

        assert task1 != task2

    def test_tasks_with_different_completed_status_are_not_equal(self) -> None:
        """Test that tasks with different completed status are not equal."""
        task1 = Task(id=1, description="Buy groceries", completed=False)
        task2 = Task(id=1, description="Buy groceries", completed=True)

        assert task1 != task2


class TestTaskRepresentation:
    """Tests for Task string representation."""

    def test_repr_includes_id_and_description(self) -> None:
        """Test that __repr__ includes id and description."""
        task = Task(id=1, description="Buy groceries")

        repr_str = repr(task)

        assert "1" in repr_str
        assert "Buy groceries" in repr_str

    def test_str_representation_incomplete_task(self) -> None:
        """Test string representation of incomplete task."""
        task = Task(id=1, description="Buy groceries", completed=False)

        str_repr = str(task)

        assert "[ ]" in str_repr
        assert "1:" in str_repr
        assert "Buy groceries" in str_repr

    def test_str_representation_complete_task(self) -> None:
        """Test string representation of complete task."""
        task = Task(id=2, description="Walk the dog", completed=True)

        str_repr = str(task)

        assert "[X]" in str_repr
        assert "2:" in str_repr
        assert "Walk the dog" in str_repr
