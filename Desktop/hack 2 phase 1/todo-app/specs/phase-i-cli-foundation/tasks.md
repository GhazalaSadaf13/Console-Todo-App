# Tasks: Phase I - CLI Foundation

**Input**: Design documents from `/specs/phase-i-cli-foundation/`
**Prerequisites**: plan.md, spec.md, data-model.md
**Tests**: pytest for unit tests
**Status**: ALL TASKS COMPLETED

## Format: `[ID] [P?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **Reference**: Links to spec.md (User Stories, FRs) and plan.md sections

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] **T001** Create project directory structure per plan.md
  - Create: `src/models/`, `src/services/`, `src/cli/`, `tests/unit/`
  - Create: `__init__.py` files in each directory
  - Reference: plan.md lines 53-74

- [X] **T002** Create `requirements.txt`
  - Add: `pytest>=7.0.0` (only dependency for Phase I)
  - Reference: plan.md line 15

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

### Data Model

- [X] **T003** [P] Create Task dataclass in `src/models/task.py`
  - Fields: `id: int`, `description: str`, `completed: bool = False`
  - Use `@dataclass` decorator
  - Reference: plan.md lines 105-112, data-model.md

- [X] **T004** [P] Create unit tests for Task model in `tests/unit/test_task.py`
  - Test: Task creation with valid data
  - Test: Task equality comparison
  - Test: Task string representation
  - Reference: data-model.md "Testing Requirements"

### Service Layer

- [X] **T005** [P] Create custom exceptions in `src/services/exceptions.py`
  - `TaskNotFoundError(Exception)` - raised when task ID not found
  - Reference: plan.md line 97

- [X] **T006** Create TaskService class in `src/services/task_service.py`
  - Initialize: `self._tasks: List[Task] = []`, `self._next_id: int = 1`
  - Reference: plan.md lines 121-137

- [X] **T007** [P] Implement TaskService unit tests in `tests/unit/test_task_service.py`
  - Test: TaskService initialization
  - Test: add_task with valid description
  - Test: add_task rejects empty description (raises ValueError)
  - Reference: plan.md lines 125-127

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Add Task (Priority: P1) MVP

**Goal**: Users can add new tasks to their todo list

**Independent Test**: Run CLI, select "Add Task", enter description, verify task appears in list

### Tests for Add Task

- [X] **T008** [P] Add tests for TaskService.add_task in `tests/unit/test_task_service.py`
  - Test: add_task returns Task with correct id (starts at 1)
  - Test: add_task increments ID counter correctly
  - Test: multiple add_task calls create sequential IDs
  - Reference: spec.md "User Story 1" acceptance criteria

### Implementation for Add Task

- [X] **T009** Implement TaskService.add_task(description: str) -> Task
  - Validate: description.strip() is non-empty, raise ValueError if not
  - Create: Task with new ID and completed=False
  - Append: to self._tasks list
  - Return: the created Task
  - Reference: spec.md FR-001, plan.md lines 127-128

- [X] **T010** Implement CLI handler for "Add Task" in `src/cli/app.py`
  - Prompt: "Enter task description: "
  - Input: Get description via input()
  - Validate: Non-empty after strip
  - Call: task_service.add_task(description)
  - Display: "Task added! (ID: {task.id})"
  - Handle: ValueError with "Description cannot be empty."
  - Reference: spec.md "User Story 1" acceptance criteria, plan.md lines 169-170

---

## Phase 4: User Story 2 - View Task List (Priority: P1) MVP

**Goal**: Users can see all their tasks with completion status

**Independent Test**: Add tasks, select "View Tasks", verify all tasks show with [ ] or [X] status

### Tests for View Tasks

- [X] **T011** [P] Add tests for TaskService.get_all_tasks in `tests/unit/test_task_service.py`
  - Test: get_all_tasks returns empty list when no tasks
  - Test: get_all_tasks returns all tasks in order
  - Test: get_all_tasks reflects completion status correctly
  - Reference: spec.md "User Story 2" acceptance criteria

### Implementation for View Tasks

- [X] **T012** Implement TaskService.get_all_tasks() -> List[Task]
  - Return: copy of self._tasks list
  - Reference: spec.md FR-003, plan.md lines 128-129

- [X] **T013** Implement CLI handler for "View Tasks" in `src/cli/app.py`
  - Call: task_service.get_all_tasks()
  - If empty: Display "No tasks yet. Add a task to get started."
  - If not empty: Display each task on separate line
  - Format: "[ ] {id}: {description}" for incomplete
  - Format: "[X] {id}: {description}" for complete
  - Reference: spec.md "User Story 2" acceptance criteria, plan.md lines 48-50

---

## Phase 5: User Story 3 - Toggle Completion (Priority: P1) MVP

**Goal**: Users can mark tasks as complete or incomplete

**Independent Test**: Add task (shows [ ]), toggle (shows [X]), toggle again (shows [ ])

### Tests for Toggle

- [X] **T014** [P] Add tests for TaskService.toggle_task in `tests/unit/test_task_service.py`
  - Test: toggle_task changes completed False -> True
  - Test: toggle_task changes completed True -> False
  - Test: toggle_task raises TaskNotFoundError for invalid ID
  - Reference: spec.md "User Story 5" acceptance criteria

### Implementation for Toggle

- [X] **T015** Implement TaskService.get_task(task_id: int) -> Optional[Task]
  - Search: self._tasks for matching id
  - Return: Task if found, None if not found
  - Reference: spec.md FR-006, plan.md lines 129-130

- [X] **T016** Implement TaskService.toggle_task(task_id: int) -> Task
  - Call: get_task(task_id), raise TaskNotFoundError if None
  - Toggle: task.completed = not task.completed
  - Return: updated Task
  - Reference: spec.md FR-006, plan.md lines 132-133

- [X] **T017** Implement CLI handler for "Toggle Completion" in `src/cli/app.py`
  - Prompt: "Enter task ID: "
  - Parse: input as integer
  - Call: task_service.toggle_task(task_id)
  - Display: "Task marked complete!" or "Task marked incomplete!"
  - Handle: TaskNotFoundError with "Task not found..."
  - Handle: ValueError with "Invalid ID..."
  - Reference: spec.md "User Story 5" acceptance criteria, plan.md line 172

---

## Phase 6: User Story 4 - Update Task (Priority: P1) MVP

**Goal**: Users can modify task descriptions

**Independent Test**: Add task, update it, verify new description is shown

### Tests for Update

- [X] **T018** [P] Add tests for TaskService.update_task in `tests/unit/test_task_service.py`
  - Test: update_task changes description correctly
  - Test: update_task raises ValueError for empty description
  - Test: update_task raises TaskNotFoundError for invalid ID
  - Reference: spec.md "User Story 3" acceptance criteria

### Implementation for Update

- [X] **T019** Implement TaskService.update_task(task_id: int, new_description: str) -> Task
  - Call: get_task(task_id), raise TaskNotFoundError if None
  - Validate: new_description.strip() non-empty, raise ValueError if not
  - Update: task.description = new_description.strip()
  - Return: updated Task
  - Reference: spec.md FR-004, plan.md lines 130-131

- [X] **T020** Implement CLI handler for "Update Task" in `src/cli/app.py`
  - Prompt: "Enter task ID: "
  - Prompt: "Enter new description: "
  - Parse: ID as integer
  - Call: task_service.update_task(task_id, description)
  - Display: "Task updated!"
  - Handle: TaskNotFoundError with "Task not found..."
  - Handle: ValueError with "Description cannot be empty."
  - Reference: spec.md "User Story 3" acceptance criteria, plan.md lines 170-171

---

## Phase 7: User Story 5 - Delete Task (Priority: P2)

**Goal**: Users can remove tasks from their list

**Independent Test**: Add tasks, delete one, verify it's gone from the list

### Tests for Delete

- [X] **T021** [P] Add tests for TaskService.delete_task in `tests/unit/test_task_service.py`
  - Test: delete_task removes task from list
  - Test: delete_task raises TaskNotFoundError for invalid ID
  - Test: other tasks remain after deletion
  - Reference: spec.md "User Story 4" acceptance criteria

### Implementation for Delete

- [X] **T022** Implement TaskService.delete_task(task_id: int) -> None
  - Find: index of task with matching id
  - Raise: TaskNotFoundError if not found
  - Remove: task from self._tasks list
  - Reference: spec.md FR-005, plan.md lines 131-132

- [X] **T023** Implement CLI handler for "Delete Task" in `src/cli/app.py`
  - Prompt: "Enter task ID: "
  - Parse: input as integer
  - Call: task_service.delete_task(task_id)
  - Display: "Task deleted!"
  - Handle: TaskNotFoundError with "Task not found..."
  - Handle: ValueError with "Invalid ID..."
  - Reference: spec.md "User Story 4" acceptance criteria, plan.md line 171

---

## Phase 8: Application Flow & Error Handling

**Purpose**: Main menu loop and cross-cutting error handling

### Main Application

- [X] **T024** Implement main menu loop in `src/cli/app.py`
  - Display: Menu with 6 options (1-5 + Exit)
  - Get: user input via input("Enter choice: ")
  - Validate: input is 1-6, reprompt on invalid
  - Dispatch: to appropriate handler method
  - Loop: until user selects 6 (Exit)
  - Reference: plan.md lines 143-163

- [X] **T025** Create main entry point in `src/cli/app.py`
  - Create: `if __name__ == "__main__":` block
  - Instantiate: TaskService
  - Call: main menu loop
  - Reference: quickstart.md "Running the App"

### Input Validation & Error Handling

- [X] **T026** Add comprehensive input validation in `src/cli/app.py`
  - Validate: Menu choice is numeric 1-6
  - Validate: Task ID is positive integer
  - Validate: Description is non-empty
  - Display: Clear error messages for each case
  - Reference: spec.md FR-007, plan.md lines 174-179

- [X] **T027** Add edge case handling for empty list operations
  - View: Already handled in T013 (shows "No tasks yet...")
  - Update/Delete/Toggle: Check if list empty, display appropriate message
  - Reference: spec.md "Edge Cases", plan.md line 110

---

## Phase 9: Integration & Validation

**Purpose**: Verify all components work together correctly

- [X] **T028** Run full pytest suite
  - Execute: `pytest tests/ -v`
  - Result: 32/32 tests passed
  - Reference: quickstart.md "Testing"

- [X] **T029** Manual validation per quickstart.md
  - Test: All 5 operations work correctly
  - Test: Error messages display correctly
  - Test: Application exits cleanly
  - Reference: quickstart.md, success criteria SC-001 through SC-004

- [X] **T030** Update quickstart.md with any adjustments
  - Document: Any changes discovered during validation
  - Reference: quickstart.md

---

## Execution Summary

### Completed Phases

| Phase | Status | Tasks Completed |
|-------|--------|-----------------|
| Phase 1: Setup | ✅ DONE | T001-T002 |
| Phase 2: Foundational | ✅ DONE | T003-T007 |
| Phase 3: Add Task | ✅ DONE | T008-T010 |
| Phase 4: View Tasks | ✅ DONE | T011-T013 |
| Phase 5: Toggle | ✅ DONE | T014-T017 |
| Phase 6: Update | ✅ DONE | T018-T020 |
| Phase 7: Delete | ✅ DONE | T021-T023 |
| Phase 8: App Flow | ✅ DONE | T024-T027 |
| Phase 9: Validation | ✅ DONE | T028-T030 |

### Test Results

```
============================= test session starts =============================
platform win32 -- Python 3.13.0
collected 32 items

tests/unit/test_task.py::TestTaskCreation::test_task_creation_with_valid_data PASSED
tests/unit/test_task.py::TestTaskCreation::test_task_creation_with_default_completed PASSED
tests/unit/test_task.py::TestTaskCreation::test_task_completed_can_be_set PASSED
tests/unit/test_task.py::TestTaskEquality::test_tasks_with_same_data_are_equal PASSED
tests/unit/test_task.py::TestTaskEquality::test_tasks_with_different_ids_are_not_equal PASSED
tests/unit/test_task.py::TestTaskEquality::test_tasks_with_different_descriptions_are_not_equal PASSED
tests/unit/test_task.py::TestTaskEquality::test_tasks_with_different_completed_status_are_not_equal PASSED
tests/unit/test_task.py::TestTaskRepresentation::test_repr_includes_id_and_description PASSED
tests/unit/test_task.py::TestTaskRepresentation::test_str_representation_incomplete_task PASSED
tests/unit/test_task.py::TestTaskRepresentation::test_str_representation_complete_task PASSED
tests/unit/test_task_service.py::TestTaskServiceInitialization::test_initialization_creates_empty_list PASSED
tests/unit/test_task_service.py::TestTaskServiceInitialization::test_initialization_starts_id_counter_at_one PASSED
tests/unit/test_task_service.py::TestAddTask::test_add_task_creates_task_with_correct_id PASSED
tests/unit/test_task_service.py::TestAddTask::test_add_task_increments_id_counter PASSED
tests/unit/test_task_service.py::TestAddTask::test_add_task_rejects_empty_description PASSED
tests/unit/test_task_service.py::TestAddTask::test_add_task_rejects_whitespace_only PASSED
tests/unit/test_task_service.py::TestAddTask::test_add_task_strips_whitespace PASSED
tests/unit/test_task_service.py::TestGetAllTasks::test_get_all_tasks_returns_empty_list_when_no_tasks PASSED
tests/unit/test_task_service.py::TestGetAllTasks::test_get_all_tasks_returns_all_tasks_in_order PASSED
tests/unit/test_task_service.py::TestGetAllTasks::test_get_all_tasks_returns_copy PASSED
tests/unit/test_task_service.py::TestGetTask::test_get_task_returns_task_when_found PASSED
tests/unit/test_task_service.py::TestGetTask::test_get_task_returns_none_when_not_found PASSED
tests/unit/test_task_service.py::TestUpdateTask::test_update_task_changes_description PASSED
tests/unit/test_task_service.py::TestUpdateTask::test_update_task_raises_for_nonexistent_task PASSED
tests/unit/test_task_service.py::TestUpdateTask::test_update_task_rejects_empty_description PASSED
tests/unit/test_task_service.py::TestUpdateTask::test_update_task_strips_whitespace PASSED
tests/unit/test_task_service.py::TestDeleteTask::test_delete_task_removes_task PASSED
tests/unit/test_task_service.py::TestDeleteTask::test_delete_task_raises_for_nonexistent_task PASSED
tests/unit/test_task_service.py::TestDeleteTask::test_delete_task_preserves_other_tasks PASSED
tests/unit/test_task_service.py::TestToggleTask::test_toggle_task_changes_incomplete_to_complete PASSED
tests/unit/test_task_service.py::TestToggleTask::test_toggle_task_changes_complete_to_incomplete PASSED
tests/unit/test_task_service.py::TestToggleTask::test_toggle_task_raises_for_nonexistent_task PASSED

============================= 32 passed in 0.92s ==============================
```

### Manual CLI Validation

Verified workflow:
1. Add Task - Creates task with sequential ID
2. View Tasks - Shows [ ] for incomplete, [X] for complete
3. Toggle Completion - Changes status correctly
4. Update Task - Updates description correctly
5. Delete Task - Removes task, preserves other tasks
6. Exit - Clean shutdown

---

**Phase I Implementation: COMPLETE**
