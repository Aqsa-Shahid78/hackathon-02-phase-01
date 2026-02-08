---
id: 002
title: Phase One Console Todo Spec
stage: spec
date: 2026-02-08
surface: agent
model: claude-opus-4-6
feature: 001-console-todo-app
branch: 001-console-todo-app
user: architect
command: /sp.specify
labels: ["spec", "phase-1", "console-todo", "in-memory"]
links:
  spec: specs/001-console-todo-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-console-todo-app/spec.md
  - specs/001-console-todo-app/checklists/requirements.md
tests:
  - null
---

## Prompt

/sp.specify Phase I: In-Memory Python Console Todo Application

Target audience:
- Evaluators reviewing agentic development workflows
- Developers learning Spec-Kit Plus and Claude Code
- Technical reviewers assessing clean architecture and process quality

Objective:
- Build a fully functional command-line Todo application
- Store all data in memory (no persistence)
- Demonstrate agentic development: specification → planning → task breakdown → implementation via Claude Code

Core functionality scope:
- Add new todo tasks
- Update existing tasks
- Delete tasks
- View all tasks
- Mark tasks as completed

Extended functionality:
- Task priorities (high / medium / low)
- Tags or categories (e.g., work, home)
- Search todos by keyword
- Filter todos by status, priority, or date
- Sort todos by due date, priority, or alphabetical order

Success criteria:
- All five basic todo operations work correctly via console interaction
- Search, filter, and sort behave deterministically and correctly
- Tasks exist only in memory and reset on program restart
- Console UX is clear, predictable, and user-friendly
- Code follows clean code principles and logical separation of concerns
- Project runs successfully on Python 3.13+

Constraints:
- In-memory storage only (no files, no databases)
- Console-based interface only (no GUI, no web)
- No external task-management libraries
- No manual coding; all code generated via Claude Code
- Use Spec-Kit Plus workflow strictly

Technology stack:
- Python 3.13+
- UV for environment and dependency management
- Claude Code for implementation

Not building:
- Data persistence or file storage
- User authentication or multi-user support
- GUI or web-based interfaces
- API endpoints or networking
- AI-driven task recommendations or NLP parsing

## Response snapshot

Created feature specification for Phase I Console Todo App on branch `001-console-todo-app`. Defined 4 user stories: (P1) Basic CRUD, (P2) Priority & Tag Management, (P2) Due Date Management, (P3) Search/Filter/Sort. Authored 18 functional requirements (FR-001 through FR-018), 1 key entity (Todo), 9 success criteria, 6 edge cases, and 5 documented assumptions. Quality checklist passed all items — no clarifications needed. Spec is ready for `/sp.plan`.

## Outcome

- ✅ Impact: Complete feature specification created; branch and directory structure initialized
- 🧪 Tests: N/A (specification artifact, not code)
- 📁 Files: specs/001-console-todo-app/spec.md, specs/001-console-todo-app/checklists/requirements.md
- 🔁 Next prompts: /sp.clarify (optional) or /sp.plan (recommended)
- 🧠 Reflection: User input was thorough; zero NEEDS CLARIFICATION markers required. All defaults documented in Assumptions section.

## Evaluation notes (flywheel)

- Failure modes observed: PowerShell script failed on positional parameter for history/prompts directory; manually created directory as fallback
- Graders run and results (PASS/FAIL): Spec quality checklist — all items PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
