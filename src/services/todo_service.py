from datetime import date, datetime

from src.models.enums import Priority, Status
from src.models.todo import Todo
from src.services.todo_repository import TodoRepository

_SKIP = object()


class TodoService:
    def __init__(self, repository: TodoRepository) -> None:
        self._repository = repository

    def add_todo(
        self,
        title: str,
        priority: str = "medium",
        tags: list[str] | None = None,
        due_date: str | None = None,
    ) -> Todo:
        title = title.strip()
        if not title:
            raise ValueError("Title cannot be empty")
        priority_enum = self._parse_priority(priority)
        due_date_parsed = self._parse_date(due_date)
        todo = Todo(
            id=0,
            title=title,
            priority=priority_enum,
            tags=tags if tags is not None else [],
            due_date=due_date_parsed,
            created_at=datetime.now(),
        )
        return self._repository.add(todo)

    def get_all_todos(self) -> list[Todo]:
        return self._repository.get_all()

    def get_todo_by_id(self, todo_id: int) -> Todo:
        return self._repository.get_by_id(todo_id)

    def update_todo(
        self,
        todo_id: int,
        title: str | None = None,
        priority: str | None = None,
        tags: list[str] | None = _SKIP,
        due_date: str | None | object = _SKIP,
    ) -> Todo:
        todo = self._repository.get_by_id(todo_id)
        if title is not None:
            title = title.strip()
            if not title:
                raise ValueError("Title cannot be empty")
            todo.title = title
        if priority is not None:
            todo.priority = self._parse_priority(priority)
        if tags is not _SKIP:
            todo.tags = tags if tags is not None else []
        if due_date is not _SKIP:
            todo.due_date = self._parse_date(due_date)
        return self._repository.update(todo)

    def complete_todo(self, todo_id: int) -> Todo:
        todo = self._repository.get_by_id(todo_id)
        if todo.status == Status.COMPLETED:
            raise ValueError("Todo is already completed")
        todo.status = Status.COMPLETED
        return self._repository.update(todo)

    def delete_todo(self, todo_id: int) -> Todo:
        return self._repository.delete(todo_id)

    def search_todos(self, keyword: str) -> list[Todo]:
        keyword_lower = keyword.lower()
        return [
            todo
            for todo in self._repository.get_all()
            if keyword_lower in todo.title.lower()
        ]

    def filter_todos(
        self,
        status: str | None = None,
        priority: str | None = None,
        tag: str | None = None,
    ) -> list[Todo]:
        todos = self._repository.get_all()
        if status is not None:
            status_enum = self._parse_status(status)
            todos = [t for t in todos if t.status == status_enum]
        if priority is not None:
            priority_enum = self._parse_priority(priority)
            todos = [t for t in todos if t.priority == priority_enum]
        if tag is not None:
            todos = [t for t in todos if tag in t.tags]
        return todos

    def sort_todos(
        self,
        todos: list[Todo],
        sort_by: str,
        ascending: bool = True,
    ) -> list[Todo]:
        if sort_by == "due_date":
            with_date = [t for t in todos if t.due_date is not None]
            without_date = [t for t in todos if t.due_date is None]
            with_date.sort(key=lambda t: t.due_date, reverse=not ascending)
            return with_date + without_date
        elif sort_by == "priority":
            return sorted(
                todos,
                key=lambda t: t.priority.sort_order,
                reverse=not ascending,
            )
        elif sort_by == "title":
            return sorted(
                todos,
                key=lambda t: t.title.lower(),
                reverse=not ascending,
            )
        else:
            raise ValueError(
                "Invalid sort field. Choose: due_date, priority, title"
            )

    @staticmethod
    def _parse_priority(value: str) -> Priority:
        value = value.strip().lower()
        try:
            return Priority(value)
        except ValueError:
            raise ValueError(
                "Invalid priority. Choose: high, medium, low"
            )

    @staticmethod
    def _parse_status(value: str) -> Status:
        value = value.strip().lower()
        try:
            return Status(value)
        except ValueError:
            raise ValueError(
                "Invalid status. Choose: pending, completed"
            )

    @staticmethod
    def _parse_date(value: str | None) -> date | None:
        if value is None:
            return None
        value = value.strip()
        if not value:
            return None
        try:
            return date.fromisoformat(value)
        except ValueError:
            raise ValueError("Invalid date format. Use YYYY-MM-DD")
