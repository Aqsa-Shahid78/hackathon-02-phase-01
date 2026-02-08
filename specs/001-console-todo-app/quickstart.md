# Quickstart: Phase I — In-Memory Console Todo App

**Branch**: `001-console-todo-app` | **Date**: 2026-02-08

## Prerequisites

- Python 3.13+
- UV (Python package manager)

## Setup

```bash
# Clone and navigate to the project
cd phase-01

# Create virtual environment and install dependencies
uv sync

# Or if no dependencies yet (Phase I uses stdlib only):
uv venv
source .venv/bin/activate  # Linux/macOS
# or
.venv\Scripts\activate     # Windows
```

## Run the Application

```bash
uv run python -m src.cli.main
```

Or if the virtual environment is activated:

```bash
python -m src.cli.main
```

## Run Tests

```bash
uv run pytest tests/ -v
```

## Usage

The application presents a numbered menu:

```text
=== Todo Manager ===
1. Add todo
2. View all todos
3. Update todo
4. Complete todo
5. Delete todo
6. Search todos
7. Filter todos
8. Sort todos
9. Exit

Select an option:
```

### Adding a Todo

Select option 1 and follow the prompts:
- **Title** (required): The task description
- **Priority** (optional): high, medium, or low (default: medium)
- **Tags** (optional): Comma-separated labels (e.g., "work, urgent")
- **Due date** (optional): Date in YYYY-MM-DD format

### Viewing Todos

Select option 2 to see all todos with their ID, title, status,
priority, tags, and due date.

### Updating a Todo

Select option 3, enter the todo ID, then modify any field.
Press Enter to skip fields you don't want to change.

### Completing a Todo

Select option 4 and enter the todo ID to mark it as completed.

### Deleting a Todo

Select option 5 and enter the todo ID to remove it.

### Search, Filter, Sort

Options 6-8 provide keyword search, criteria-based filtering,
and multi-field sorting.

## Data Persistence

There is none. All todos exist only in memory and are lost when
the application exits. This is by design for Phase I.

## Validation

The quickstart is validated when:
- [ ] Application starts and displays menu
- [ ] A todo can be created, viewed, updated, completed, and deleted
- [ ] Search, filter, and sort produce correct results
- [ ] Invalid input shows clear error messages (no crashes)
- [ ] Exiting and restarting yields an empty todo list
