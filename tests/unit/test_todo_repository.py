import pytest

from src.models.todo import Todo
from src.services.todo_repository import TodoRepository


class TestTodoRepository:
    def setup_method(self):
        self.repo = TodoRepository()

    def test_add_assigns_id(self):
        todo = Todo(id=0, title="Task 1")
        result = self.repo.add(todo)
        assert result.id == 1

    def test_add_increments_id(self):
        t1 = self.repo.add(Todo(id=0, title="Task 1"))
        t2 = self.repo.add(Todo(id=0, title="Task 2"))
        assert t1.id == 1
        assert t2.id == 2

    def test_get_by_id(self):
        self.repo.add(Todo(id=0, title="Task 1"))
        result = self.repo.get_by_id(1)
        assert result.title == "Task 1"

    def test_get_by_id_not_found(self):
        with pytest.raises(KeyError, match="Todo with ID 99 not found"):
            self.repo.get_by_id(99)

    def test_get_all_empty(self):
        assert self.repo.get_all() == []

    def test_get_all_returns_all(self):
        self.repo.add(Todo(id=0, title="Task 1"))
        self.repo.add(Todo(id=0, title="Task 2"))
        result = self.repo.get_all()
        assert len(result) == 2

    def test_update(self):
        self.repo.add(Todo(id=0, title="Original"))
        todo = self.repo.get_by_id(1)
        todo.title = "Updated"
        self.repo.update(todo)
        assert self.repo.get_by_id(1).title == "Updated"

    def test_update_not_found(self):
        todo = Todo(id=99, title="Ghost")
        with pytest.raises(KeyError, match="Todo with ID 99 not found"):
            self.repo.update(todo)

    def test_delete(self):
        self.repo.add(Todo(id=0, title="Task 1"))
        deleted = self.repo.delete(1)
        assert deleted.title == "Task 1"
        assert self.repo.get_all() == []

    def test_delete_not_found(self):
        with pytest.raises(KeyError, match="Todo with ID 99 not found"):
            self.repo.delete(99)

    def test_id_no_reuse_after_delete(self):
        self.repo.add(Todo(id=0, title="Task 1"))
        self.repo.delete(1)
        t2 = self.repo.add(Todo(id=0, title="Task 2"))
        assert t2.id == 2
