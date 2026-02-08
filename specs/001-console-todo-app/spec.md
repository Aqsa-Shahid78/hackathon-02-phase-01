# Feature Specification: Phase I — In-Memory Console Todo App

**Feature Branch**: `001-console-todo-app`
**Created**: 2026-02-08
**Status**: Draft
**Input**: User description: "Phase I: In-Memory Python Console Todo Application"

## User Scenarios & Testing *(mandatory)*

### User Story 1 — Basic Todo CRUD (Priority: P1)

As a user, I can create, view, update, and delete todo items through
a console menu so that I can manage my tasks during a single session.

**Why this priority**: CRUD operations are the foundational capability.
Without them, no other feature (search, filter, sort) has meaning.
This is the minimum viable product.

**Independent Test**: Launch the application, create a todo, view the
list, update the todo's title, mark it complete, and delete it. Each
operation produces visible confirmation and the list reflects the change.

**Acceptance Scenarios**:

1. **Given** the application is running with no todos, **When** I select
   "Add todo" and enter a title "Buy groceries", **Then** the system
   creates a todo with an auto-assigned ID, status "pending", default
   priority "medium", no tags, no due date, and confirms creation.
2. **Given** one or more todos exist, **When** I select "View all todos",
   **Then** the system displays all todos with ID, title, status,
   priority, tags, and due date in a readable format.
3. **Given** a todo with ID 1 exists, **When** I select "Update todo"
   and change its title to "Buy organic groceries", **Then** the system
   updates the title and confirms the change.
4. **Given** a todo with ID 1 exists and its status is "pending",
   **When** I select "Complete todo" and provide ID 1, **Then** the
   system sets its status to "completed" and confirms.
5. **Given** a todo with ID 1 exists, **When** I select "Delete todo"
   and provide ID 1, **Then** the system removes it from the list and
   confirms deletion.
6. **Given** I attempt to update or delete a todo with a non-existent
   ID, **When** I submit the action, **Then** the system displays a
   clear error message and returns to the menu.

---

### User Story 2 — Priority and Tag Management (Priority: P2)

As a user, I can assign priorities (high, medium, low) and tags
(e.g., "work", "home") to my todos so that I can organize them
by importance and category.

**Why this priority**: Priorities and tags add organizational depth
on top of basic CRUD. They also enable the filtering and sorting
features in User Story 3.

**Independent Test**: Create a todo with priority "high" and tag
"work", then view it to confirm priority and tags display correctly.
Update the priority to "low" and add a second tag "urgent".

**Acceptance Scenarios**:

1. **Given** I am adding a new todo, **When** I optionally specify
   priority as "high", **Then** the todo is created with priority
   "high" instead of the default "medium".
2. **Given** I am adding a new todo, **When** I optionally specify
   tags "work, urgent", **Then** the todo is created with both tags
   attached.
3. **Given** a todo exists with priority "medium", **When** I update
   its priority to "low", **Then** the priority changes and the
   system confirms.
4. **Given** a todo exists with tag "work", **When** I add tag "home",
   **Then** the todo now has both tags and the system confirms.
5. **Given** I specify an invalid priority (e.g., "critical"), **When**
   I submit, **Then** the system rejects the input with a clear error
   listing valid options.

---

### User Story 3 — Search, Filter, and Sort (Priority: P3)

As a user, I can search todos by keyword, filter by status/priority/tag,
and sort by due date, priority, or title so that I can quickly find
and organize my tasks.

**Why this priority**: These are power-user features that depend on
basic CRUD (P1) and metadata (P2) being in place. They enhance
usability but are not required for core task management.

**Independent Test**: Create several todos with varying priorities,
tags, statuses, and due dates. Search by a keyword in the title.
Filter by status "completed". Sort by priority descending.

**Acceptance Scenarios**:

1. **Given** multiple todos exist with titles "Buy groceries",
   "Buy books", and "Clean kitchen", **When** I search for "Buy",
   **Then** the system returns exactly "Buy groceries" and "Buy books".
2. **Given** todos exist with statuses "pending" and "completed",
   **When** I filter by status "pending", **Then** only pending
   todos are displayed.
3. **Given** todos exist with priorities "high", "medium", and "low",
   **When** I filter by priority "high", **Then** only high-priority
   todos are displayed.
4. **Given** todos exist with tags "work" and "home", **When** I
   filter by tag "work", **Then** only todos tagged "work" are shown.
5. **Given** todos exist with different due dates, **When** I sort
   by due date ascending, **Then** todos are ordered from earliest
   to latest due date (todos without due dates appear at the end).
6. **Given** todos exist with different priorities, **When** I sort
   by priority descending, **Then** todos are ordered high → medium
   → low.
7. **Given** I search for a keyword that matches no todos, **When**
   the results are displayed, **Then** the system shows a "No results
   found" message.
8. **Given** I combine a filter (status "pending") with a sort
   (priority descending), **When** results are displayed, **Then**
   only pending todos appear, sorted high → medium → low.

---

### User Story 4 — Due Date Management (Priority: P2)

As a user, I can optionally assign a due date to a todo so that I
can track deadlines and sort/filter by date.

**Why this priority**: Due dates are a common organizational attribute
and enable time-based sorting and filtering from User Story 3.

**Independent Test**: Create a todo with a due date of "2026-03-01",
view it to confirm the date displays, update the due date to
"2026-04-15", and create another todo without a due date.

**Acceptance Scenarios**:

1. **Given** I am adding a new todo, **When** I optionally provide a
   due date "2026-03-01", **Then** the todo is created with that due
   date displayed.
2. **Given** I add a todo without specifying a due date, **When** I
   view it, **Then** the due date field shows "None" or is omitted.
3. **Given** a todo with a due date exists, **When** I update the due
   date to a new value, **Then** the system confirms the change.
4. **Given** I enter an invalid date format (e.g., "March First"),
   **When** I submit, **Then** the system rejects the input with a
   clear message specifying the expected format (YYYY-MM-DD).

---

### Edge Cases

- What happens when the user enters an empty title? The system MUST
  reject it with a clear error message.
- What happens when the user enters a duplicate title? The system
  MUST allow it (titles are not unique; IDs are).
- What happens when the user requests to view/filter/sort an empty
  list? The system MUST display a "No todos found" message.
- What happens when the user enters a very long title (>200 chars)?
  The system MUST accept it (no arbitrary length limit).
- What happens when the user enters special characters in the title?
  The system MUST accept them without error.
- What happens when all todos are deleted and the user adds a new one?
  The ID MUST NOT reuse previously deleted IDs within the same session.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide an interactive console menu
  displaying all available operations.
- **FR-002**: System MUST support creating a todo with a required
  title and optional priority, tags, and due date.
- **FR-003**: System MUST auto-assign a unique, monotonically
  increasing integer ID to each new todo.
- **FR-004**: System MUST support viewing all todos in a formatted,
  readable table or list.
- **FR-005**: System MUST support updating a todo's title, priority,
  tags, and due date by ID.
- **FR-006**: System MUST support marking a todo as "completed" by ID.
- **FR-007**: System MUST support deleting a todo by ID.
- **FR-008**: System MUST validate all inputs and display clear error
  messages for invalid data (empty title, invalid priority, bad date
  format, non-existent ID).
- **FR-009**: System MUST support three priority levels: high, medium,
  low. Default priority MUST be "medium".
- **FR-010**: System MUST support assigning zero or more text tags
  to a todo.
- **FR-011**: System MUST support searching todos by keyword
  (case-insensitive substring match on title).
- **FR-012**: System MUST support filtering todos by status (pending,
  completed), priority (high, medium, low), and tag.
- **FR-013**: System MUST support sorting todos by due date, priority,
  or title (alphabetical), in ascending or descending order.
- **FR-014**: System MUST allow combining filters with sort in a
  single operation.
- **FR-015**: System MUST store all data in memory only; no data
  persists beyond the current runtime session.
- **FR-016**: System MUST provide a clean exit command that terminates
  the application gracefully.
- **FR-017**: System MUST display a confirmation message after every
  successful create, update, delete, or complete operation.
- **FR-018**: System MUST accept due dates in ISO 8601 format
  (YYYY-MM-DD) and reject other formats with a clear error.

### Key Entities

- **Todo**: Represents a single task. Attributes: id (integer,
  auto-assigned), title (string, required), status (pending |
  completed), priority (high | medium | low), tags (list of strings),
  due_date (date or None), created_at (datetime, auto-set).

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: All five core operations (add, view, update, complete,
  delete) produce correct, verifiable results through console output.
- **SC-002**: Search returns all and only todos whose titles contain
  the search keyword (case-insensitive).
- **SC-003**: Filter returns all and only todos matching the specified
  criteria (status, priority, or tag).
- **SC-004**: Sort produces a deterministic ordering consistent with
  the specified field and direction.
- **SC-005**: The application starts and presents a usable menu
  within 2 seconds on standard hardware.
- **SC-006**: Every invalid input (empty title, bad ID, invalid
  priority, malformed date) produces a specific, actionable error
  message rather than a crash or traceback.
- **SC-007**: Restarting the application yields an empty todo list,
  confirming no persistence.
- **SC-008**: The console interface requires no documentation beyond
  the on-screen menu to complete all operations.
- **SC-009**: The application runs successfully on Python 3.13+ with
  zero external dependencies beyond the standard library.

### Assumptions

- Users interact one at a time (single-user, single-session).
- The number of todos per session is small enough that in-memory
  storage and linear search/filter/sort are acceptable (no need
  for indexing or pagination).
- Console width is at least 80 characters for readable output.
- Users are comfortable with numeric IDs for referencing todos.
- Date input follows ISO 8601 (YYYY-MM-DD); no timezone handling
  is required.
