# Implementation Plan: Phase I - CLI Foundation

**Branch**: `phase-i-cli-foundation` | **Date**: 2025-12-29 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/phase-i-cli-foundation/spec.md`

## Summary

Build an in-memory Python console application for todo management with menu-driven CLI interface. Single-user, no persistence, supports five operations: Add, View, Update, Delete, and Toggle completion status. Follows clean architecture with clear separation between domain logic (Task model, service layer) and CLI presentation.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: Click (CLI framework) or built-in input() for simplicity
**Storage**: In-memory Python list/dict (no persistence)
**Testing**: pytest for unit tests
**Target Platform**: Cross-platform console (Linux, macOS, Windows)
**Project Type**: Single CLI application
**Performance Goals**: N/A (single user, in-memory operations are sub-millisecond)
**Constraints**: No databases, no files, no web frameworks, no external services
**Scale/Scope**: Single user, <1000 tasks in memory, session duration only

## Constitution Check

*GATE: Must pass before proceeding to implementation*

**Reference**: `.specify/memory/constitution.md`

| Principle | Check | Status |
|-----------|-------|--------|
| Article I: Spec-Driven | Has approved spec.md? | PASS |
| Article II: No Feature Invention | All features in spec? | PASS |
| Article III: Phase Scoping | Within current phase boundaries? | PASS |
| Article IV: Technology | Uses approved stack only? | PASS |
| Article V: Quality | Follows clean architecture? | PASS |

**Phase Boundary Check**: Phase I
- Features in scope: Add Task, View Task List, Update Task, Delete Task, Toggle Completion
- Features explicitly excluded: Database persistence, REST API, Web UI, Multiple users, Tags/Categories, Search/Filter

## Project Structure

### Documentation (this feature)

```text
specs/phase-i-cli-foundation/
├── plan.md              # This file
├── spec.md              # Feature specification
├── data-model.md        # Task entity definition
├── quickstart.md        # Running the CLI
└── tasks.md             # Phase 2 output (/sp.tasks - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
# Single project structure
src/
├── models/
│   └── task.py          # Task entity class
├── services/
│   └── task_service.py  # Business logic (CRUD operations)
├── cli/
│   └── app.py           # Menu loop and user interaction
└── __init__.py

tests/
├── unit/
│   └── test_task_service.py
│   └── test_task.py
└── __init__.py

requirements.txt
README.md
```

**Structure Decision**: Simple 3-layer structure following clean architecture principles:
- `models/` - Domain entities (Task), pure business data
- `services/` - Use cases and business logic, operates on Task instances
- `CLI/` - User interface, handles input/output, delegates to services

Dependencies flow inward: CLI → Services → Models. No framework dependencies in models.

---

## Phase 0: Research & Decisions

*Research complete - no unknowns requiring external investigation.*

### Design Decisions

| Decision | Chosen | Rationale |
|----------|--------|-----------|
| CLI Framework | Built-in input() + print() | Eliminates dependency, simpler code, sufficient for menu-based interaction |
| Task Storage | Python list with simple dicts or dataclass | Native Python, no ORM, easy to test, fits memory-only requirement |
| ID Generation | Counter variable (max_id + 1) | Simple, deterministic, no gaps, sequential IDs |
| Task Representation | dataclass | Type safety, auto-generated __repr__/__eq__, clean code |
| Error Handling | Exceptions with try/except at CLI layer | Separation of concerns; services raise errors, CLI handles display |

---

## Phase 1: Data Model

*See `data-model.md` for detailed entity design.*

**Task Entity**:
```python
@dataclass
class Task:
    id: int
    description: str
    completed: bool = False
```

**Validation Rules**:
- `id`: Must be positive integer, unique within session
- `description`: Must be non-empty string (stripped of leading/trailing whitespace)
- `completed`: Boolean, defaults to False

---

## Phase 2: Service Layer

**TaskService Interface**:

| Method | Parameters | Returns | Errors Raised |
|--------|------------|---------|---------------|
| `add_task(description)` | str | Task | ValueError if empty |
| `get_all_tasks()` | None | List[Task] | None |
| `get_task(task_id)` | int | Optional[Task] | None (returns None) |
| `update_task(task_id, new_description)` | int, str | Task | ValueError, TaskNotFoundError |
| `delete_task(task_id)` | int | None | TaskNotFoundError |
| `toggle_task(task_id)` | int | Task | TaskNotFoundError |

**Implementation Details**:
- Tasks stored in `self._tasks: List[Task]`
- ID counter stored in `self._next_id: int`
- No external state - purely in-memory

---

## Phase 3: CLI Layer

### Menu Structure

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

### Control Flow

1. Display menu
2. Get user input (1-6)
3. Dispatch to appropriate handler
4. Handle errors and display results
5. Return to menu (unless Exit selected)

### Input Handling

| Operation | Inputs Required | Validation |
|-----------|-----------------|------------|
| Add Task | Task description | Non-empty after strip |
| Update Task | Task ID, new description | Valid int ID, non-empty description |
| Delete Task | Task ID | Valid int ID, existing task |
| Toggle Task | Task ID | Valid int ID, existing task |

### Error Display

All errors are caught at CLI layer and displayed as user-friendly messages:
- "Task not found. Please check the ID and try again."
- "Description cannot be empty."
- "Invalid choice. Please enter a number 1-6."

---

## Complexity Tracking

*No constitutional violations - all implementation choices are minimal and necessary.*

| Aspect | Design Choice | Simpler Alternative | Why Rejected |
|--------|---------------|---------------------|--------------|
| Task storage | dataclass | Plain dict | dataclass provides type safety and cleaner code |
| CLI | input()/print() | Click framework | Adds dependency, overkill for simple menu |
| ID generation | Counter | UUID | Sequential IDs are user-friendly; UUID adds complexity |
| Error handling | Custom exceptions | Return codes | Exceptions enable proper flow control, clearer code |

---

## Success Criteria (from spec)

- **SC-001**: Users can add a task and see it in the list within 30 seconds of launching
- **SC-002**: All five operations complete successfully with valid input
- **SC-003**: Error handling provides clear feedback for invalid inputs
- **SC-004**: No data corruption or loss during session

---

**Next Step**: Run `/sp.tasks` to generate implementation tasks from this plan.
