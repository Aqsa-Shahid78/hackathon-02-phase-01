import pytest

from src.models.enums import Priority, Status
from src.services.todo_repository import TodoRepository
from src.services.todo_service import TodoService


class TestTodoServiceCRUD:
    def setup_method(self):
        self.repo = TodoRepository()
        self.service = TodoService(self.repo)

    def test_add_todo_with_defaults(self):
        todo = self.service.add_todo("Buy groceries")
        assert todo.id == 1
        assert todo.title == "Buy groceries"
        assert todo.status == Status.PENDING
        assert todo.priority == Priority.MEDIUM
        assert todo.tags == []
        assert todo.due_date is None

    def test_add_todo_empty_title(self):
        with pytest.raises(ValueError, match="Title cannot be empty"):
            self.service.add_todo("")

    def test_add_todo_whitespace_title(self):
        with pytest.raises(ValueError, match="Title cannot be empty"):
            self.service.add_todo("   ")

    def test_get_all_todos(self):
        self.service.add_todo("Task 1")
        self.service.add_todo("Task 2")
        todos = self.service.get_all_todos()
        assert len(todos) == 2

    def test_get_all_todos_empty(self):
        assert self.service.get_all_todos() == []

    def test_update_todo_title(self):
        self.service.add_todo("Original")
        updated = self.service.update_todo(1, title="Updated")
        assert updated.title == "Updated"

    def test_update_todo_empty_title(self):
        self.service.add_todo("Original")
        with pytest.raises(ValueError, match="Title cannot be empty"):
            self.service.update_todo(1, title="")

    def test_update_todo_not_found(self):
        with pytest.raises(KeyError, match="Todo with ID 99 not found"):
            self.service.update_todo(99, title="Ghost")

    def test_complete_todo(self):
        self.service.add_todo("Task")
        completed = self.service.complete_todo(1)
        assert completed.status == Status.COMPLETED

    def test_complete_todo_already_completed(self):
        self.service.add_todo("Task")
        self.service.complete_todo(1)
        with pytest.raises(ValueError, match="Todo is already completed"):
            self.service.complete_todo(1)

    def test_complete_todo_not_found(self):
        with pytest.raises(KeyError, match="Todo with ID 99 not found"):
            self.service.complete_todo(99)

    def test_delete_todo(self):
        self.service.add_todo("Task")
        deleted = self.service.delete_todo(1)
        assert deleted.title == "Task"
        assert self.service.get_all_todos() == []

    def test_delete_todo_not_found(self):
        with pytest.raises(KeyError, match="Todo with ID 99 not found"):
            self.service.delete_todo(99)


class TestTodoServicePriorityTags:
    def setup_method(self):
        self.repo = TodoRepository()
        self.service = TodoService(self.repo)

    def test_add_with_priority(self):
        todo = self.service.add_todo("Task", priority="high")
        assert todo.priority == Priority.HIGH

    def test_add_with_invalid_priority(self):
        with pytest.raises(ValueError, match="Invalid priority"):
            self.service.add_todo("Task", priority="critical")

    def test_update_priority(self):
        self.service.add_todo("Task")
        updated = self.service.update_todo(1, priority="low")
        assert updated.priority == Priority.LOW

    def test_update_invalid_priority(self):
        self.service.add_todo("Task")
        with pytest.raises(ValueError, match="Invalid priority"):
            self.service.update_todo(1, priority="critical")

    def test_add_with_tags(self):
        todo = self.service.add_todo("Task", tags=["work", "urgent"])
        assert todo.tags == ["work", "urgent"]

    def test_update_tags(self):
        self.service.add_todo("Task", tags=["work"])
        updated = self.service.update_todo(1, tags=["work", "home"])
        assert updated.tags == ["work", "home"]


class TestTodoServiceDueDate:
    def setup_method(self):
        self.repo = TodoRepository()
        self.service = TodoService(self.repo)

    def test_add_with_due_date(self):
        todo = self.service.add_todo("Task", due_date="2026-03-01")
        from datetime import date
        assert todo.due_date == date(2026, 3, 1)

    def test_add_with_no_due_date(self):
        todo = self.service.add_todo("Task")
        assert todo.due_date is None

    def test_add_with_invalid_date(self):
        with pytest.raises(ValueError, match="Invalid date format"):
            self.service.add_todo("Task", due_date="March First")

    def test_update_due_date(self):
        self.service.add_todo("Task", due_date="2026-03-01")
        from datetime import date
        updated = self.service.update_todo(1, due_date="2026-04-15")
        assert updated.due_date == date(2026, 4, 15)

    def test_update_due_date_to_none(self):
        self.service.add_todo("Task", due_date="2026-03-01")
        updated = self.service.update_todo(1, due_date=None)
        assert updated.due_date is None


class TestTodoServiceSearch:
    def setup_method(self):
        self.repo = TodoRepository()
        self.service = TodoService(self.repo)
        self.service.add_todo("Buy groceries")
        self.service.add_todo("Buy books")
        self.service.add_todo("Clean kitchen")

    def test_search_keyword_match(self):
        results = self.service.search_todos("Buy")
        assert len(results) == 2
        titles = [t.title for t in results]
        assert "Buy groceries" in titles
        assert "Buy books" in titles

    def test_search_case_insensitive(self):
        results = self.service.search_todos("buy")
        assert len(results) == 2

    def test_search_no_match(self):
        results = self.service.search_todos("xyz")
        assert results == []

    def test_search_empty_keyword(self):
        results = self.service.search_todos("")
        assert len(results) == 3


class TestTodoServiceFilter:
    def setup_method(self):
        self.repo = TodoRepository()
        self.service = TodoService(self.repo)
        self.service.add_todo("Task 1", priority="high", tags=["work"])
        self.service.add_todo("Task 2", priority="low", tags=["home"])
        self.service.add_todo("Task 3", priority="high", tags=["work"])
        self.service.complete_todo(2)

    def test_filter_by_status_pending(self):
        results = self.service.filter_todos(status="pending")
        assert len(results) == 2

    def test_filter_by_status_completed(self):
        results = self.service.filter_todos(status="completed")
        assert len(results) == 1
        assert results[0].title == "Task 2"

    def test_filter_by_priority(self):
        results = self.service.filter_todos(priority="high")
        assert len(results) == 2

    def test_filter_by_tag(self):
        results = self.service.filter_todos(tag="work")
        assert len(results) == 2

    def test_filter_combined(self):
        results = self.service.filter_todos(status="pending", priority="high")
        assert len(results) == 2

    def test_filter_invalid_status(self):
        with pytest.raises(ValueError, match="Invalid status"):
            self.service.filter_todos(status="unknown")

    def test_filter_invalid_priority(self):
        with pytest.raises(ValueError, match="Invalid priority"):
            self.service.filter_todos(priority="critical")

    def test_filter_no_criteria(self):
        results = self.service.filter_todos()
        assert len(results) == 3


class TestTodoServiceSort:
    def setup_method(self):
        self.repo = TodoRepository()
        self.service = TodoService(self.repo)
        self.service.add_todo("Banana", priority="low", due_date="2026-03-15")
        self.service.add_todo("Apple", priority="high", due_date="2026-01-10")
        self.service.add_todo("Cherry", priority="medium")

    def test_sort_by_title_ascending(self):
        todos = self.service.get_all_todos()
        result = self.service.sort_todos(todos, "title", ascending=True)
        assert [t.title for t in result] == ["Apple", "Banana", "Cherry"]

    def test_sort_by_title_descending(self):
        todos = self.service.get_all_todos()
        result = self.service.sort_todos(todos, "title", ascending=False)
        assert [t.title for t in result] == ["Cherry", "Banana", "Apple"]

    def test_sort_by_priority_ascending(self):
        todos = self.service.get_all_todos()
        result = self.service.sort_todos(todos, "priority", ascending=True)
        assert result[0].priority == Priority.HIGH
        assert result[1].priority == Priority.MEDIUM
        assert result[2].priority == Priority.LOW

    def test_sort_by_priority_descending(self):
        todos = self.service.get_all_todos()
        result = self.service.sort_todos(todos, "priority", ascending=False)
        assert result[0].priority == Priority.LOW
        assert result[2].priority == Priority.HIGH

    def test_sort_by_due_date_ascending(self):
        todos = self.service.get_all_todos()
        result = self.service.sort_todos(todos, "due_date", ascending=True)
        assert result[0].title == "Apple"
        assert result[1].title == "Banana"
        assert result[2].title == "Cherry"
        assert result[2].due_date is None

    def test_sort_by_due_date_descending(self):
        todos = self.service.get_all_todos()
        result = self.service.sort_todos(todos, "due_date", ascending=False)
        assert result[0].title == "Banana"
        assert result[1].title == "Apple"
        assert result[2].title == "Cherry"

    def test_sort_invalid_field(self):
        todos = self.service.get_all_todos()
        with pytest.raises(ValueError, match="Invalid sort field"):
            self.service.sort_todos(todos, "unknown")

    def test_sort_does_not_modify_input(self):
        todos = self.service.get_all_todos()
        original_order = [t.title for t in todos]
        self.service.sort_todos(todos, "title")
        assert [t.title for t in todos] == original_order


class TestTodoServiceEdgeCases:
    def setup_method(self):
        self.repo = TodoRepository()
        self.service = TodoService(self.repo)

    def test_duplicate_titles_allowed(self):
        t1 = self.service.add_todo("Same title")
        t2 = self.service.add_todo("Same title")
        assert t1.id != t2.id
        assert len(self.service.get_all_todos()) == 2

    def test_long_title_accepted(self):
        long_title = "A" * 300
        todo = self.service.add_todo(long_title)
        assert todo.title == long_title

    def test_special_characters_in_title(self):
        special_title = "Buy milk & eggs @store #urgent (today!)"
        todo = self.service.add_todo(special_title)
        assert todo.title == special_title

    def test_id_no_reuse_after_delete(self):
        self.service.add_todo("Task 1")
        self.service.delete_todo(1)
        t2 = self.service.add_todo("Task 2")
        assert t2.id == 2
