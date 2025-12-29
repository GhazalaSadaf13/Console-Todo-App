"""Todo CLI Application - Menu-driven interface for task management."""

from src.models.task import Task
from src.services.exceptions import TaskNotFoundError
from src.services.task_service import TaskService


def display_menu() -> None:
    """Display the main menu."""
    print("\n=== Todo App ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Toggle Completion")
    print("6. Exit")
    print()


def handle_add_task(service: TaskService) -> None:
    """Handle the Add Task operation."""
    description = input("Enter task description: ")
    if not description:
        print("Description cannot be empty.")
        return

    try:
        task = service.add_task(description)
        print(f"Task added! (ID: {task.id})")
    except ValueError as e:
        print(str(e))


def handle_view_tasks(service: TaskService) -> None:
    """Handle the View Tasks operation."""
    tasks = service.get_all_tasks()
    if not tasks:
        print("No tasks yet. Add a task to get started.")
        return

    print("\nTasks:")
    for task in tasks:
        print(f"  {task}")


def handle_update_task(service: TaskService) -> None:
    """Handle the Update Task operation."""
    if not service.get_all_tasks():
        print("No tasks available. Add a task first.")
        return

    try:
        task_id = int(input("Enter task ID: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return

    description = input("Enter new description: ")
    if not description:
        print("Description cannot be empty.")
        return

    try:
        service.update_task(task_id, description)
        print("Task updated!")
    except TaskNotFoundError:
        print(f"Task with ID {task_id} not found.")
    except ValueError as e:
        print(str(e))


def handle_delete_task(service: TaskService) -> None:
    """Handle the Delete Task operation."""
    if not service.get_all_tasks():
        print("No tasks available. Add a task first.")
        return

    try:
        task_id = int(input("Enter task ID: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return

    try:
        service.delete_task(task_id)
        print("Task deleted!")
    except TaskNotFoundError:
        print(f"Task with ID {task_id} not found.")


def handle_toggle_task(service: TaskService) -> None:
    """Handle the Toggle Completion operation."""
    if not service.get_all_tasks():
        print("No tasks available. Add a task first.")
        return

    try:
        task_id = int(input("Enter task ID: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return

    try:
        task = service.toggle_task(task_id)
        if task.completed:
            print("Task marked complete!")
        else:
            print("Task marked incomplete!")
    except TaskNotFoundError:
        print(f"Task with ID {task_id} not found.")


def main() -> None:
    """Main application loop."""
    service = TaskService()

    while True:
        display_menu()

        choice = input("Enter choice: ").strip()

        if choice == "1":
            handle_add_task(service)
        elif choice == "2":
            handle_view_tasks(service)
        elif choice == "3":
            handle_update_task(service)
        elif choice == "4":
            handle_delete_task(service)
        elif choice == "5":
            handle_toggle_task(service)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number 1-6.")


if __name__ == "__main__":
    main()
