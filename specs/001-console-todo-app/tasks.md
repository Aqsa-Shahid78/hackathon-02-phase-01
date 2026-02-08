# Tasks: Phase I — In-Memory Console Todo App

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/

**Tests**: Included — plan.md defines test structure and Principle IV (Production-Minded Design) requires production-quality practices.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths follow plan.md structure:
  - `src/models/` → Domain Layer
  - `src/services/` → Application Layer
  - `src/cli/` → Presentation Layer
  - `tests/unit/` → Unit tests
  - `tests/integration/` → Integration tests

---

## Phase 1: Setup

**Purpose**: Project initialization, package structure, and tooling configuration

- [ ] T001 Initialize UV project with pyproject.toml at repository root (name: "todo-app", python >= 3.13, dev dependency: pytest)
- [ ] T002 Create package structure with __init__.py files: src/__init__.py, src/models/__init__.py, src/services/__init__.py, src/cli/__init__.py, tests/__init__.py, tests/unit/__init__.py, tests/integration/__init__.py

**Checkpoint**: `uv sync` succeeds and `uv run pytest --co` collects zero tests without error

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Domain model and storage layer that ALL user stories depend on

**CRITICAL**: No user story work can begin until this phase is complete

- [ ] T003 [P] Create Priority enum (HIGH, MEDIUM, LOW with sort_order property) and Status enum (PENDING, COMPLETED) in src/models/enums.py
- [ ] T004 [P] Create Todo dataclass with all fields (id, title, status, priority, tags, due_date, created_at) and field defaults per data-model.md in src/models/todo.py
- [ ] T005 Implement TodoRepository with dict storage, ID generation, and CRUD methods (add, get_by_id, get_all, update, delete) in src/services/todo_repository.py (depends on T003, T004)
- [ ] T006 Implement TodoService with add_todo, get_all_todos, get_todo_by_id, update_todo, complete_todo, delete_todo methods per service contract in src/services/todo_service.py (depends on T005)
- [ ] T007 [P] Create todo display formatters (single todo detail view, multi-todo list view) handling all fields including optional due_date and tags in src/cli/formatters.py (depends on T003, T004)
- [ ] T008 [P] Write unit tests for Priority/Status enums (values, sort_order) in tests/unit/test_enums.py
- [ ] T009 [P] Write unit tests for Todo dataclass (creation with defaults, field types, created_at auto-set) in tests/unit/test_todo_model.py
- [ ] T010 Write unit tests for TodoRepository (add, get_by_id, get_all, update, delete, ID monotonic increase, ID no reuse after delete, KeyError on missing ID) in tests/unit/test_todo_repository.py (depends on T005)
- [ ] T011 Write unit tests for TodoService basic CRUD (add_todo, get_all_todos, update_todo, complete_todo, delete_todo, validation errors) in tests/unit/test_todo_service.py (depends on T006)

**Checkpoint**: `uv run pytest tests/unit/ -v` — all foundational tests pass. TodoService CRUD contract verified.

---

## Phase 3: User Story 1 — Basic Todo CRUD (Priority: P1) MVP

**Goal**: Users can add, view, update, complete, and delete todos via interactive console menu

**Independent Test**: Launch app, create a todo with title only (defaults for priority/tags/due_date), view it, update its title, mark it complete, delete it. Each operation shows confirmation.

### Implementation for User Story 1

- [ ] T012 [US1] Implement menu display (numbered options 1-9) and main input loop with option routing in src/cli/menu.py (depends on T006, T007)
- [ ] T013 [US1] Implement "Add todo" handler — prompt for title (required), use defaults for priority/tags/due_date, call service.add_todo, display confirmation with formatter in src/cli/menu.py (depends on T012)
- [ ] T014 [US1] Implement "View all todos" handler — call service.get_all_todos, display formatted list or "No todos found" message in src/cli/menu.py (depends on T012)
- [ ] T015 [US1] Implement "Update todo" handler — prompt for ID, then prompt for new title (Enter to skip), call service.update_todo, display confirmation in src/cli/menu.py (depends on T012)
- [ ] T016 [US1] Implement "Complete todo" handler — prompt for ID, call service.complete_todo, display confirmation in src/cli/menu.py (depends on T012)
- [ ] T017 [US1] Implement "Delete todo" handler — prompt for ID, call service.delete_todo, display confirmation in src/cli/menu.py (depends on T012)
- [ ] T018 [US1] Implement "Exit" handler — print goodbye message and exit loop cleanly in src/cli/menu.py (depends on T012)
- [ ] T019 [US1] Implement main entry point — instantiate TodoRepository, TodoService, Menu; start REPL loop in src/cli/main.py (depends on T012)
- [ ] T020 [US1] Add error handling to all CLI handlers — catch ValueError/KeyError from service, display user-friendly error messages, return to menu in src/cli/menu.py (depends on T013-T018)
- [ ] T021 [US1] Write integration test for full CRUD flow (add → view → update → complete → delete) using mocked input/output in tests/integration/test_cli_flows.py (depends on T019)

**Checkpoint**: `uv run python -m src.cli.main` starts, shows menu. Full CRUD cycle works via console. `uv run pytest tests/ -v` — all tests pass. US1 is independently functional.

---

## Phase 4: User Story 2 — Priority and Tag Management (Priority: P2)

**Goal**: Users can assign and update priorities and tags when creating or updating todos

**Independent Test**: Add a todo with priority "high" and tags "work, urgent". View it — priority and tags display correctly. Update priority to "low", add tag "home". View again — changes reflected.

### Implementation for User Story 2

- [ ] T022 [US2] Extend "Add todo" handler — add optional prompts for priority (Enter for default "medium") and tags (comma-separated, Enter for none) in src/cli/menu.py (depends on T013)
- [ ] T023 [US2] Extend "Update todo" handler — add optional prompts for priority (Enter to skip) and tags (Enter to skip) in src/cli/menu.py (depends on T015)
- [ ] T024 [US2] Add priority validation to service — reject invalid priority strings with clear error per contract in src/services/todo_service.py (depends on T006)
- [ ] T025 [US2] Write unit tests for priority/tag handling in TodoService (add with priority, update priority, add with tags, update tags, invalid priority error) in tests/unit/test_todo_service.py (depends on T024)
- [ ] T026 [US2] Write integration test for priority and tag flow (add with priority+tags → view → update priority → update tags → verify display) in tests/integration/test_cli_flows.py (depends on T022, T023)

**Checkpoint**: Todos can be created and updated with priority and tags. Invalid priority input shows clear error. `uv run pytest tests/ -v` — all tests pass.

---

## Phase 5: User Story 4 — Due Date Management (Priority: P2)

**Goal**: Users can optionally assign and update due dates on todos

**Independent Test**: Add a todo with due date "2026-03-01". View it — date displays. Update due date to "2026-04-15". Add a todo without due date — shows "None".

### Implementation for User Story 4

- [ ] T027 [US4] Extend "Add todo" handler — add optional prompt for due date (YYYY-MM-DD format, Enter for none) with date parsing and validation in src/cli/menu.py (depends on T022)
- [ ] T028 [US4] Extend "Update todo" handler — add optional prompt for due date (Enter to skip) with date parsing and validation in src/cli/menu.py (depends on T023)
- [ ] T029 [US4] Add due date validation to service — parse ISO 8601 string to date object, reject invalid formats with clear error per contract in src/services/todo_service.py (depends on T024)
- [ ] T030 [US4] Write unit tests for due date handling in TodoService (add with due_date, update due_date, invalid date format error, None due_date) in tests/unit/test_todo_service.py (depends on T029)
- [ ] T031 [US4] Write integration test for due date flow (add with date → view → update date → add without date → verify display) in tests/integration/test_cli_flows.py (depends on T027, T028)

**Checkpoint**: Todos can be created and updated with optional due dates. Invalid date format shows clear error. `uv run pytest tests/ -v` — all tests pass.

---

## Phase 6: User Story 3 — Search, Filter, and Sort (Priority: P3)

**Goal**: Users can search by keyword, filter by status/priority/tag, and sort by due date/priority/title

**Independent Test**: Create several todos with varying attributes. Search for "Buy" — returns matching titles. Filter by status "pending" — shows only pending. Sort by priority descending — high first.

### Implementation for User Story 3

- [ ] T032 [US3] Implement search_todos in TodoService — case-insensitive substring match on title, return matching list in src/services/todo_service.py (depends on T006)
- [ ] T033 [US3] Implement filter_todos in TodoService — filter by status, priority, and/or tag with AND logic, validate filter values in src/services/todo_service.py (depends on T032)
- [ ] T034 [US3] Implement sort_todos in TodoService — sort by due_date, priority, or title in ascending/descending order, None due_dates at end in src/services/todo_service.py (depends on T033)
- [ ] T035 [US3] Implement "Search todos" CLI handler — prompt for keyword, call service.search_todos, display results or "No results found" in src/cli/menu.py (depends on T032)
- [ ] T036 [US3] Implement "Filter todos" CLI handler — prompt for optional status, priority, and tag criteria, call service.filter_todos, display results in src/cli/menu.py (depends on T033)
- [ ] T037 [US3] Implement "Sort todos" CLI handler — prompt for sort field and direction, optionally combine with filter, call service.sort_todos, display results in src/cli/menu.py (depends on T034)
- [ ] T038 [US3] Write unit tests for search_todos (keyword match, case insensitivity, no matches, empty keyword) in tests/unit/test_todo_service.py (depends on T032)
- [ ] T039 [US3] Write unit tests for filter_todos (by status, by priority, by tag, combined filters, invalid filter values) in tests/unit/test_todo_service.py (depends on T033)
- [ ] T040 [US3] Write unit tests for sort_todos (by due_date, by priority, by title, ascending/descending, None due_dates at end) in tests/unit/test_todo_service.py (depends on T034)
- [ ] T041 [US3] Write integration test for search/filter/sort flow (create varied todos → search → filter → sort → combined filter+sort) in tests/integration/test_cli_flows.py (depends on T035-T037)

**Checkpoint**: Search, filter, and sort all work correctly via console. Combined filter+sort produces correct output. `uv run pytest tests/ -v` — all tests pass. All user stories are independently functional.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Final validation, edge case handling, and code quality

- [ ] T042 [P] Verify edge cases: empty title rejection, duplicate titles allowed, empty list messages, long titles accepted, special characters accepted, ID no-reuse after delete in tests/unit/test_todo_service.py
- [ ] T043 [P] Verify console formatting handles all edge cases: todos with no tags (empty list display), todos with no due_date (None display), long titles (no truncation) in src/cli/formatters.py
- [ ] T044 Run full test suite and fix any failures: `uv run pytest tests/ -v`
- [ ] T045 Run quickstart.md validation: verify all checklist items pass via manual console interaction
- [ ] T046 [P] Verify application runs on Python 3.13+ with zero external runtime dependencies: `uv run python -m src.cli.main`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion — BLOCKS all user stories
- **US1 (Phase 3)**: Depends on Foundational phase completion — MVP
- **US2 (Phase 4)**: Depends on US1 (extends CLI handlers from Phase 3)
- **US4 (Phase 5)**: Depends on US2 (extends same CLI handlers)
- **US3 (Phase 6)**: Depends on Foundational phase (service methods are independent), but CLI handlers benefit from US2+US4 being complete (full Todo display)
- **Polish (Phase 7)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) — No dependencies on other stories
- **User Story 2 (P2)**: Extends US1's CLI handlers — depends on US1 completion
- **User Story 4 (P2)**: Extends US2's CLI handlers — depends on US2 completion
- **User Story 3 (P3)**: Service logic independent of other stories; CLI handlers depend on US4 (full input prompts in place)

### Within Each User Story

- Service methods before CLI handlers
- CLI handlers before integration tests
- Core implementation before error handling refinement
- Story complete before moving to next priority

### Parallel Opportunities

- T003 + T004: Enums and Todo model (different files, no dependencies)
- T007 + T008 + T009: Formatters and enum/model unit tests (after T003+T004)
- T042 + T043 + T046: Polish tasks (independent concerns)

---

## Parallel Example: Foundational Phase

```bash
# Launch model creation in parallel (different files):
Task: "Create Priority/Status enums in src/models/enums.py"
Task: "Create Todo dataclass in src/models/todo.py"

# After models complete, launch tests + formatters in parallel:
Task: "Write enum unit tests in tests/unit/test_enums.py"
Task: "Write Todo model unit tests in tests/unit/test_todo_model.py"
Task: "Create formatters in src/cli/formatters.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL — blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test US1 independently via console
5. Demo-ready: basic CRUD todo app works

### Incremental Delivery

1. Setup + Foundational → Foundation ready
2. Add US1 → Test independently → MVP ready
3. Add US2 → Test independently → Priority + Tags work
4. Add US4 → Test independently → Due Dates work
5. Add US3 → Test independently → Search/Filter/Sort work
6. Polish → All edge cases verified → Feature complete

### Execution Order (sequential, single developer)

```text
T001 → T002 → (T003 ∥ T004) → T005 → T006 → (T007 ∥ T008 ∥ T009) →
T010 → T011 → T012 → T013 → T014 → T015 → T016 → T017 → T018 →
T019 → T020 → T021 → T022 → T023 → T024 → T025 → T026 → T027 →
T028 → T029 → T030 → T031 → T032 → T033 → T034 → T035 → T036 →
T037 → T038 → T039 → T040 → T041 → (T042 ∥ T043 ∥ T046) → T044 → T045
```

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- US2 and US4 are both P2; US2 goes first because tags and priorities are simpler than date parsing and US4 builds on the same CLI handler extensions
