# Implementation Plan: Phase I — In-Memory Console Todo App

**Branch**: `001-console-todo-app` | **Date**: 2026-02-08 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/001-console-todo-app/spec.md`

## Summary

Build an interactive, menu-driven console Todo application in Python
3.13+ with zero external runtime dependencies. The application provides
full CRUD operations, priority/tag management, due dates, search,
filter, and sort — all stored in memory. Architecture follows a
three-layer design (Domain → Service → CLI) aligned with the
constitution's Separation of Concerns principle, keeping the domain
model portable for future phases.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (standard library only: `dataclasses`, `enum`, `datetime`, `typing`)
**Dev Dependencies**: pytest, UV
**Storage**: In-memory `dict[int, Todo]`
**Testing**: pytest + unittest.mock
**Target Platform**: Cross-platform (Windows, macOS, Linux console)
**Project Type**: Single project
**Performance Goals**: Menu display within 2 seconds (SC-005)
**Constraints**: No external runtime dependencies, no persistence, no GUI
**Scale/Scope**: Single-user, single-session, small todo count (no pagination needed)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| # | Principle | Gate | Status |
|---|-----------|------|--------|
| I | Simplicity First | No external runtime dependencies; simplest viable architecture | PASS |
| II | Incremental Scalability | Phase I is self-contained; domain model designed for Phase II portability | PASS |
| III | Separation of Concerns | Three-layer architecture: models, services, cli — domain has no framework deps | PASS |
| IV | Production-Minded Design | Input validation, error handling, clear contracts defined | PASS |
| V | Developer Experience | Idiomatic Python, readable layout, quickstart.md included | PASS |
| — | Phase I Guidelines | Python-only, in-memory, CRUD via console, no persistence | PASS |
| — | Constraints & Standards | Environment-driven config (N/A for Phase I), independently runnable | PASS |

**Post-design re-check**: All gates still PASS after Phase 1 design.
The three-layer architecture could be seen as mild over-engineering
per Principle I, but it directly satisfies Principle III and enables
Phase II migration — a justified trade-off documented in research.md
(R3).

## Project Structure

### Documentation (this feature)

```text
specs/001-console-todo-app/
├── plan.md                          # This file
├── spec.md                          # Feature specification
├── research.md                      # Phase 0: research decisions
├── data-model.md                    # Phase 1: entity definitions
├── quickstart.md                    # Phase 1: setup & usage guide
├── contracts/
│   └── todo-service-contract.md     # Phase 1: service API contract
└── tasks.md                         # Phase 2: task breakdown (via /sp.tasks)
```

### Source Code (repository root)

```text
src/
├── __init__.py
├── models/
│   ├── __init__.py
│   ├── todo.py              # Todo dataclass
│   └── enums.py             # Priority, Status enums
├── services/
│   ├── __init__.py
│   ├── todo_service.py      # Business logic (CRUD, search, filter, sort)
│   └── todo_repository.py   # In-memory storage (dict-based)
└── cli/
    ├── __init__.py
    ├── main.py              # Entry point, REPL loop
    ├── menu.py              # Menu display and option routing
    └── formatters.py        # Todo display formatting

tests/
├── __init__.py
├── unit/
│   ├── __init__.py
│   ├── test_todo_model.py       # Todo creation, defaults, validation
│   ├── test_enums.py            # Priority/Status enum behavior
│   ├── test_todo_repository.py  # Repository CRUD operations
│   └── test_todo_service.py     # Service logic, search, filter, sort
└── integration/
    ├── __init__.py
    └── test_cli_flows.py        # End-to-end console interaction flows

pyproject.toml                   # UV project config, pytest config
```

**Structure Decision**: Single-project layout with `src/` and `tests/`
at repository root. Three packages under `src/` map to the three
architectural layers:
- `src/models/` → Domain Layer (entities, enums, validation rules)
- `src/services/` → Application Layer (use cases, repository)
- `src/cli/` → Presentation Layer (console I/O, formatting)

This structure is the simplest that satisfies Principle III while
remaining portable to Phase II (the `models/` and `services/` packages
can be imported by a FastAPI backend without modification).

## Component Design

### Domain Layer (`src/models/`)

**`enums.py`**: Two enums — `Priority` (HIGH, MEDIUM, LOW) and
`Status` (PENDING, COMPLETED). Priority includes a `sort_order`
property for deterministic sorting.

**`todo.py`**: A `@dataclass` with all fields from the data model.
Includes a `validate()` class method for input validation. The
dataclass is a plain value object — no framework dependencies.

### Application Layer (`src/services/`)

**`todo_repository.py`**: Encapsulates the `dict[int, Todo]` storage
and ID generation. Methods: `add`, `get_by_id`, `get_all`, `update`,
`delete`. This is NOT an abstract interface — it's a concrete class
with dict storage, keeping things simple per Principle I.

**`todo_service.py`**: Orchestrates use cases by combining repository
access with validation and domain rules. Implements all operations
from the service contract: `add_todo`, `get_all_todos`,
`update_todo`, `complete_todo`, `delete_todo`, `search_todos`,
`filter_todos`, `sort_todos`. Raises `ValueError` / `KeyError` with
user-friendly messages.

### Presentation Layer (`src/cli/`)

**`main.py`**: Entry point. Creates `TodoRepository` and `TodoService`
instances (explicit dependency injection), then starts the REPL loop.

**`menu.py`**: Displays the numbered menu, reads user choice, and
dispatches to the appropriate handler function. Each handler collects
input, calls the service, and displays results or errors.

**`formatters.py`**: Formats todo objects for console display —
single-todo detail view and multi-todo table/list view. Handles
optional fields (due_date, tags) gracefully.

### Dependency Flow

```text
main.py
  └── creates TodoRepository
  └── creates TodoService(repository)
  └── creates/starts Menu(service)
        └── calls TodoService methods
              └── calls TodoRepository methods
                    └── reads/writes dict[int, Todo]
```

All dependencies point inward (CLI → Service → Repository → Dict).
The domain model (`Todo`, enums) has zero dependencies.

## Complexity Tracking

No constitution violations. The three-layer architecture is the
simplest design that satisfies both Principle I (Simplicity) and
Principle III (Separation of Concerns). No complexity justification
needed.
