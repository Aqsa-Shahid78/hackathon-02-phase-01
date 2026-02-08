# Research: Phase I — In-Memory Console Todo App

**Branch**: `001-console-todo-app` | **Date**: 2026-02-08

## Research Tasks

### R1: Python Standard Library for Console Applications

**Decision**: Use only Python 3.13+ standard library modules —
`dataclasses`, `enum`, `datetime`, `typing`, `abc`.

**Rationale**: The constitution mandates zero external dependencies
for Phase I. Python's standard library provides all required building
blocks: `dataclasses` for the Todo model, `enum` for Priority/Status,
`datetime` for timestamps and due dates, `abc` for repository
interface if needed.

**Alternatives considered**:
- `attrs` / `pydantic`: More powerful validation, but adds external
  dependency — rejected per constitution Principle I and Phase I
  guidelines.
- Plain classes without dataclasses: More verbose, less idiomatic —
  rejected per Principle V (Developer Experience).

### R2: In-Memory Storage Pattern

**Decision**: Use a Python `dict[int, Todo]` keyed by todo ID, with
a monotonically increasing counter for ID generation.

**Rationale**: Dictionary provides O(1) lookup by ID (the primary
access pattern for update, complete, delete). List iteration for
search/filter/sort is acceptable given the small-scale assumption
(spec Assumptions section).

**Alternatives considered**:
- `list[Todo]` with linear search: O(n) lookup by ID on every
  operation — rejected; dict is simpler and more efficient for the
  primary access pattern.
- SQLite in-memory: Adds query power but introduces a database
  dependency — rejected per constitution Phase I guidelines.
- OrderedDict: Unnecessary; insertion order is preserved in Python
  3.7+ dicts by default.

### R3: Layered Architecture for Console App

**Decision**: Three-layer architecture: Domain (models/enums),
Service (business logic), and CLI (console interface). No separate
"infrastructure" layer — the in-memory repository lives alongside
the service layer since there is no interface to abstract against
in Phase I.

**Rationale**: The constitution mandates Separation of Concerns
(Principle III) but also Simplicity First (Principle I). A full
4-layer architecture with repository interface + in-memory
implementation adds indirection that serves no current purpose.
The repository is a plain class with dict storage — easy to replace
in Phase II without modifying domain logic.

**Alternatives considered**:
- 4-layer with ABC repository interface: Adds `abc.ABC` base class
  and interface/implementation split. Technically cleaner for Phase II
  migration, but over-engineers Phase I — rejected per Principle I.
- Single-file script: Fastest to write but violates Principle III
  and makes Phase II migration difficult — rejected.
- Full Clean Architecture / Hexagonal: Too many abstractions for a
  console app with no I/O beyond stdin/stdout — rejected per
  Principle I.

### R4: Console Input/Output Pattern

**Decision**: Menu-driven REPL loop using `input()` and `print()`.
Numbered menu options for operations. Inline prompts for field values.

**Rationale**: A menu-driven interface is the most discoverable
pattern for console applications (SC-008: "requires no documentation
beyond the on-screen menu"). It maps naturally to FR-001.

**Alternatives considered**:
- Command-line argument parsing (`argparse`): Better for scripting,
  worse for interactive use — rejected; spec requires interactive
  console menu.
- Rich/Textual TUI frameworks: Better visual experience but adds
  external dependencies — rejected per constitution.
- Free-text command parsing: More flexible but harder to discover
  and validate — rejected per Principle V.

### R5: Testing Strategy

**Decision**: Use `pytest` as the test runner with standard library
`unittest.mock` for isolating layers. Tests organized in `tests/unit/`
and `tests/integration/`.

**Rationale**: `pytest` is the de facto standard Python test runner,
is idiomatic (Principle V), and supports simple assertion syntax.
While it is technically an external dependency, it is a development
dependency only — not a runtime dependency — which satisfies the
constitution's "zero external dependencies" constraint for the
running application.

**Alternatives considered**:
- `unittest` only: More verbose test syntax, less idiomatic for
  modern Python — acceptable but pytest preferred per Principle V.
- No tests: Violates constitution Principle IV (production-minded
  design) — rejected.

### R6: Package Management

**Decision**: Use UV for environment and dependency management per
user's technology stack specification.

**Rationale**: UV is fast, modern, and handles both virtual
environments and dependency resolution. Aligns with the user's
explicit technology stack choice.

**Alternatives considered**:
- pip + venv: Functional but slower and less ergonomic — user
  explicitly chose UV.
- Poetry: Heavier tooling than needed for Phase I — rejected.

## Summary

All technical decisions resolved. No NEEDS CLARIFICATION items remain.
The architecture is intentionally simple: three Python packages
(models, services, cli) with a dict-based in-memory store, menu-driven
REPL, and pytest for testing.
