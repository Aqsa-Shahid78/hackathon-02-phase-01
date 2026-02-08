# Service Contract: TodoService

**Branch**: `001-console-todo-app` | **Date**: 2026-02-08

Phase I uses an in-memory service layer (no HTTP API). This contract
defines the public interface of `TodoService` — the boundary between
the CLI layer and domain/storage logic.

## Operations

### add_todo

**Input**:
- `title` (str, required): Non-empty task title
- `priority` (str, optional): "high" | "medium" | "low" — default "medium"
- `tags` (list[str], optional): Zero or more tag strings — default []
- `due_date` (str | None, optional): ISO 8601 date string — default None

**Output**: Todo object with all fields populated (id auto-assigned)

**Errors**:
- Empty title → ValueError("Title cannot be empty")
- Invalid priority → ValueError("Invalid priority. Choose: high, medium, low")
- Invalid date format → ValueError("Invalid date format. Use YYYY-MM-DD")

---

### get_all_todos

**Input**: None

**Output**: list[Todo] — all todos in insertion order, or empty list

**Errors**: None

---

### get_todo_by_id

**Input**:
- `todo_id` (int, required): ID of the todo to retrieve

**Output**: Todo object

**Errors**:
- ID not found → KeyError("Todo with ID {todo_id} not found")

---

### update_todo

**Input**:
- `todo_id` (int, required): ID of the todo to update
- `title` (str | None, optional): New title (if provided)
- `priority` (str | None, optional): New priority (if provided)
- `tags` (list[str] | None, optional): New tag list (if provided)
- `due_date` (str | None | sentinel, optional): New due date (if provided)

**Output**: Updated Todo object

**Errors**:
- ID not found → KeyError("Todo with ID {todo_id} not found")
- Empty title → ValueError("Title cannot be empty")
- Invalid priority → ValueError("Invalid priority. Choose: high, medium, low")
- Invalid date → ValueError("Invalid date format. Use YYYY-MM-DD")

---

### complete_todo

**Input**:
- `todo_id` (int, required): ID of the todo to mark completed

**Output**: Updated Todo object with status COMPLETED

**Errors**:
- ID not found → KeyError("Todo with ID {todo_id} not found")
- Already completed → ValueError("Todo is already completed")

---

### delete_todo

**Input**:
- `todo_id` (int, required): ID of the todo to delete

**Output**: Deleted Todo object (for confirmation display)

**Errors**:
- ID not found → KeyError("Todo with ID {todo_id} not found")

---

### search_todos

**Input**:
- `keyword` (str, required): Search term for case-insensitive
  substring match on title

**Output**: list[Todo] — matching todos, or empty list

**Errors**: None

---

### filter_todos

**Input**:
- `status` (str | None, optional): "pending" | "completed"
- `priority` (str | None, optional): "high" | "medium" | "low"
- `tag` (str | None, optional): Tag string to match

**Output**: list[Todo] — todos matching ALL provided criteria, or
empty list. If no criteria provided, returns all todos.

**Errors**:
- Invalid status → ValueError("Invalid status. Choose: pending, completed")
- Invalid priority → ValueError("Invalid priority. Choose: high, medium, low")

---

### sort_todos

**Input**:
- `todos` (list[Todo], required): List of todos to sort
- `sort_by` (str, required): "due_date" | "priority" | "title"
- `ascending` (bool, optional): Sort direction — default True

**Output**: list[Todo] — sorted copy (input list unchanged)

**Sort behavior**:
- `due_date`: Chronological order; todos with None due_date appear
  at the end regardless of direction
- `priority`: By sort order value (HIGH=1, MEDIUM=2, LOW=3)
- `title`: Alphabetical (case-insensitive)

**Errors**:
- Invalid sort field → ValueError("Invalid sort field. Choose: due_date, priority, title")
