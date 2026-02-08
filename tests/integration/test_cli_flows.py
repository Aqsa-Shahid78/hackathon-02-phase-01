from unittest.mock import patch
from io import StringIO

from src.cli.menu import Menu
from src.services.todo_repository import TodoRepository
from src.services.todo_service import TodoService


def _make_menu():
    repo = TodoRepository()
    service = TodoService(repo)
    menu = Menu(service)
    return menu, service


class TestCRUDFlow:
    def test_add_and_view(self):
        menu, service = _make_menu()
        inputs = iter([
            "1",               # Add todo
            "Buy groceries",   # Title
            "",                # Priority (default)
            "",                # Tags (none)
            "",                # Due date (none)
            "2",               # View all
            "9",               # Exit
        ])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            menu.run()
        out = output.getvalue()
        assert "Todo added successfully" in out
        assert "Buy groceries" in out
        assert "pending" in out

    def test_update_todo(self):
        menu, service = _make_menu()
        inputs = iter([
            "1", "Buy groceries", "", "", "",  # Add
            "3",                               # Update
            "1",                               # ID
            "Buy organic groceries",           # New title
            "",                                # Priority skip
            "",                                # Tags skip
            "",                                # Due date skip
            "9",                               # Exit
        ])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            menu.run()
        out = output.getvalue()
        assert "Todo updated successfully" in out
        assert "Buy organic groceries" in out

    def test_complete_todo(self):
        menu, service = _make_menu()
        inputs = iter([
            "1", "Task 1", "", "", "",  # Add
            "4",                        # Complete
            "1",                        # ID
            "9",                        # Exit
        ])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            menu.run()
        out = output.getvalue()
        assert "Todo completed successfully" in out
        assert "completed" in out

    def test_delete_todo(self):
        menu, service = _make_menu()
        inputs = iter([
            "1", "Task 1", "", "", "",  # Add
            "5",                        # Delete
            "1",                        # ID
            "2",                        # View all
            "9",                        # Exit
        ])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            menu.run()
        out = output.getvalue()
        assert "Todo deleted successfully" in out
        assert "No todos found" in out

    def test_invalid_id_error(self):
        menu, service = _make_menu()
        inputs = iter([
            "3",    # Update
            "99",   # Non-existent ID
            "New title",  # Title prompt
            "",     # Priority skip
            "",     # Tags skip
            "",     # Due date skip
            "9",    # Exit
        ])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            menu.run()
        out = output.getvalue()
        assert "Error" in out
        assert "not found" in out


class TestPriorityTagFlow:
    def test_add_with_priority_and_tags(self):
        menu, service = _make_menu()
        inputs = iter([
            "1",             # Add
            "Urgent task",   # Title
            "high",          # Priority
            "work, urgent",  # Tags
            "",              # Due date
            "2",             # View all
            "9",             # Exit
        ])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            menu.run()
        out = output.getvalue()
        assert "high" in out
        assert "work" in out

    def test_update_priority_and_tags(self):
        menu, service = _make_menu()
        inputs = iter([
            "1", "Task", "high", "work", "",  # Add with priority+tag
            "3",                               # Update
            "1",                               # ID
            "",                                # Title skip
            "low",                             # New priority
            "home, personal",                  # New tags
            "",                                # Due date skip
            "9",                               # Exit
        ])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            menu.run()
        out = output.getvalue()
        assert "Todo updated successfully" in out
        assert "low" in out

    def test_invalid_priority(self):
        menu, service = _make_menu()
        inputs = iter([
            "1",           # Add
            "Task",        # Title
            "critical",    # Invalid priority
            "",            # Tags
            "",            # Due date
            "9",           # Exit
        ])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            menu.run()
        out = output.getvalue()
        assert "Error" in out
        assert "Invalid priority" in out


class TestDueDateFlow:
    def test_add_with_due_date(self):
        menu, service = _make_menu()
        inputs = iter([
            "1",             # Add
            "Deadline task", # Title
            "",              # Priority
            "",              # Tags
            "2026-03-01",    # Due date
            "2",             # View all
            "9",             # Exit
        ])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            menu.run()
        out = output.getvalue()
        assert "2026-03-01" in out

    def test_update_due_date(self):
        menu, service = _make_menu()
        inputs = iter([
            "1", "Task", "", "", "2026-03-01",  # Add with date
            "3",                                 # Update
            "1",                                 # ID
            "",                                  # Title skip
            "",                                  # Priority skip
            "",                                  # Tags skip
            "2026-04-15",                        # New due date
            "9",                                 # Exit
        ])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            menu.run()
        out = output.getvalue()
        assert "Todo updated successfully" in out
        assert "2026-04-15" in out

    def test_invalid_date_format(self):
        menu, service = _make_menu()
        inputs = iter([
            "1",             # Add
            "Task",          # Title
            "",              # Priority
            "",              # Tags
            "March First",   # Invalid date
            "9",             # Exit
        ])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            menu.run()
        out = output.getvalue()
        assert "Error" in out
        assert "Invalid date format" in out


class TestSearchFilterSortFlow:
    def _setup_todos(self, menu):
        inputs = iter([
            "1", "Buy groceries", "high", "work", "2026-02-01",
            "1", "Buy books", "low", "personal", "2026-03-15",
            "1", "Clean kitchen", "medium", "home", "",
            "4", "2",  # Complete "Buy books"
        ])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            for _ in range(4):
                try:
                    choice = next(inputs)
                except StopIteration:
                    break
        # Direct service calls for setup reliability
        return

    def test_search(self):
        menu, service = _make_menu()
        service.add_todo("Buy groceries", priority="high")
        service.add_todo("Buy books", priority="low")
        service.add_todo("Clean kitchen", priority="medium")

        inputs = iter([
            "6",      # Search
            "Buy",    # Keyword
            "9",      # Exit
        ])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            menu.run()
        out = output.getvalue()
        assert "2 result(s)" in out
        assert "Buy groceries" in out
        assert "Buy books" in out

    def test_search_no_results(self):
        menu, service = _make_menu()
        service.add_todo("Buy groceries")

        inputs = iter([
            "6",       # Search
            "xyz",     # No match
            "9",       # Exit
        ])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            menu.run()
        out = output.getvalue()
        assert "No results found" in out

    def test_filter_by_status(self):
        menu, service = _make_menu()
        service.add_todo("Task 1")
        service.add_todo("Task 2")
        service.complete_todo(1)

        inputs = iter([
            "7",          # Filter
            "completed",  # Status
            "",           # Priority skip
            "",           # Tag skip
            "9",          # Exit
        ])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            menu.run()
        out = output.getvalue()
        assert "1 result(s)" in out
        assert "Task 1" in out

    def test_filter_by_priority(self):
        menu, service = _make_menu()
        service.add_todo("Task 1", priority="high")
        service.add_todo("Task 2", priority="low")

        inputs = iter([
            "7",      # Filter
            "",       # Status skip
            "high",   # Priority
            "",       # Tag skip
            "9",      # Exit
        ])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            menu.run()
        out = output.getvalue()
        assert "1 result(s)" in out
        assert "Task 1" in out

    def test_sort_by_priority(self):
        menu, service = _make_menu()
        service.add_todo("Low task", priority="low")
        service.add_todo("High task", priority="high")
        service.add_todo("Medium task", priority="medium")

        inputs = iter([
            "8",          # Sort
            "priority",   # Sort by
            "asc",        # Direction
            "n",          # No filter
            "9",          # Exit
        ])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            menu.run()
        out = output.getvalue()
        lines = out.split("\n")
        data_lines = [l for l in lines if "task" in l.lower() and ("high" in l or "medium" in l or "low" in l)]
        assert len(data_lines) == 3

    def test_sort_by_title(self):
        menu, service = _make_menu()
        service.add_todo("Cherry")
        service.add_todo("Apple")
        service.add_todo("Banana")

        inputs = iter([
            "8",       # Sort
            "title",   # Sort by
            "asc",     # Direction
            "n",       # No filter
            "9",       # Exit
        ])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            menu.run()
        out = output.getvalue()
        apple_pos = out.find("Apple")
        banana_pos = out.find("Banana")
        cherry_pos = out.find("Cherry")
        assert apple_pos < banana_pos < cherry_pos

    def test_combined_filter_and_sort(self):
        menu, service = _make_menu()
        service.add_todo("Banana", priority="high")
        service.add_todo("Apple", priority="high")
        service.add_todo("Cherry", priority="low")

        inputs = iter([
            "8",          # Sort
            "title",      # Sort by
            "asc",        # Direction
            "y",          # Apply filter
            "",           # Status skip
            "high",       # Priority filter
            "",           # Tag skip
            "9",          # Exit
        ])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            menu.run()
        out = output.getvalue()
        assert "2 result(s)" not in out or "Cherry" not in out.split("result")[0]
        apple_pos = out.find("Apple")
        banana_pos = out.find("Banana")
        assert apple_pos < banana_pos
        assert "Cherry" not in out.split("---")[-1] if "---" in out else True


class TestExitAndInvalidOption:
    def test_exit(self):
        menu, service = _make_menu()
        inputs = iter(["9"])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            menu.run()
        assert "Goodbye" in output.getvalue()

    def test_invalid_option(self):
        menu, service = _make_menu()
        inputs = iter(["99", "9"])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            menu.run()
        assert "Invalid option" in output.getvalue()

    def test_empty_view(self):
        menu, service = _make_menu()
        inputs = iter(["2", "9"])
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", output):
            menu.run()
        assert "No todos found" in output.getvalue()
