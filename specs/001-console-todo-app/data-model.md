# Data Model: Phase I — In-Memory Console Todo App

**Branch**: `001-console-todo-app` | **Date**: 2026-02-08

## Entities

### Todo

Represents a single task managed by the user.

| Field      | Type                    | Required | Default     | Mutable | Notes                                   |
|------------|-------------------------|----------|-------------|---------|------------------------------------------|
| id         | int                     | Yes      | Auto-assign | No      | Monotonically increasing, never reused   |
| title      | str                     | Yes      | —           | Yes     | Non-empty string, no length limit        |
| status     | Status (enum)           | Yes      | PENDING     | Yes     | Transitions: PENDING → COMPLETED only    |
| priority   | Priority (enum)         | Yes      | MEDIUM      | Yes     | HIGH, MEDIUM, LOW                        |
| tags       | list[str]               | Yes      | []          | Yes     | Zero or more free-text labels            |
| due_date   | date | None             | No       | None        | Yes     | ISO 8601 format (YYYY-MM-DD)             |
| created_at | datetime                | Yes      | Auto-set    | No      | Set at creation time, never modified     |

### Enumerations

#### Status
| Value     | Description                |
|-----------|----------------------------|
| PENDING   | Task is not yet completed  |
| COMPLETED | Task has been completed    |

**Transition rules**: Only PENDING → COMPLETED is valid. There is no
reverse transition (no "uncomplete" operation in Phase I).

#### Priority
| Value  | Sort Order | Description              |
|--------|------------|--------------------------|
| HIGH   | 1          | Highest urgency          |
| MEDIUM | 2          | Default urgency          |
| LOW    | 3          | Lowest urgency           |

**Sort order**: When sorting by priority descending, HIGH appears
first (sort order 1), then MEDIUM (2), then LOW (3).

## Validation Rules

| Rule | Field    | Constraint                                      | Error Message                                        |
|------|----------|-------------------------------------------------|------------------------------------------------------|
| V1   | title    | MUST NOT be empty or whitespace-only             | "Title cannot be empty"                              |
| V2   | priority | MUST be one of: high, medium, low                | "Invalid priority. Choose: high, medium, low"        |
| V3   | due_date | MUST be valid ISO 8601 date (YYYY-MM-DD) or None | "Invalid date format. Use YYYY-MM-DD"                |
| V4   | id       | MUST exist in repository for update/delete/complete | "Todo with ID {id} not found"                     |
| V5   | status   | MUST be PENDING to transition to COMPLETED       | "Todo is already completed"                          |

## ID Generation

- IDs are positive integers starting at 1.
- Each new todo receives `next_id`, then `next_id` increments.
- Deleted IDs are never reused within a session.
- The counter persists only in memory; resets to 1 on restart.

## Storage Structure

```text
Repository (in-memory):
  _todos: dict[int, Todo]   # ID → Todo mapping
  _next_id: int             # Next available ID (starts at 1)
```

## Relationships

Phase I has a single entity (Todo) with no relationships. Tags are
stored as a flat list of strings on the Todo entity — there is no
separate Tag entity. This decision aligns with Principle I (Simplicity
First) and can be evolved in later phases if tag management becomes
more complex.
