from datetime import date, datetime

from src.models.enums import Priority, Status
from src.models.todo import Todo


class TestTodoCreation:
    def test_create_with_defaults(self):
        todo = Todo(id=1, title="Test task")
        assert todo.id == 1
        assert todo.title == "Test task"
        assert todo.status == Status.PENDING
        assert todo.priority == Priority.MEDIUM
        assert todo.tags == []
        assert todo.due_date is None
        assert isinstance(todo.created_at, datetime)

    def test_create_with_all_fields(self):
        due = date(2026, 3, 1)
        todo = Todo(
            id=2,
            title="Full task",
            status=Status.COMPLETED,
            priority=Priority.HIGH,
            tags=["work", "urgent"],
            due_date=due,
        )
        assert todo.id == 2
        assert todo.title == "Full task"
        assert todo.status == Status.COMPLETED
        assert todo.priority == Priority.HIGH
        assert todo.tags == ["work", "urgent"]
        assert todo.due_date == due

    def test_created_at_auto_set(self):
        before = datetime.now()
        todo = Todo(id=1, title="Test")
        after = datetime.now()
        assert before <= todo.created_at <= after

    def test_tags_default_independent(self):
        todo1 = Todo(id=1, title="First")
        todo2 = Todo(id=2, title="Second")
        todo1.tags.append("work")
        assert todo2.tags == []
