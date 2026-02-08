from src.cli.formatters import format_todo_detail, format_todo_list
from src.services.todo_service import TodoService

MENU_TEXT = """
=== Todo Manager ===
1. Add todo
2. View all todos
3. Update todo
4. Complete todo
5. Delete todo
6. Search todos
7. Filter todos
8. Sort todos
9. Exit

Select an option: """


class Menu:
    def __init__(self, service: TodoService) -> None:
        self._service = service
        self._running = True

    def run(self) -> None:
        self._running = True
        while self._running:
            try:
                choice = input(MENU_TEXT).strip()
                self._dispatch(choice)
            except (EOFError, KeyboardInterrupt):
                self._handle_exit()

    def _dispatch(self, choice: str) -> None:
        handlers = {
            "1": self._handle_add,
            "2": self._handle_view_all,
            "3": self._handle_update,
            "4": self._handle_complete,
            "5": self._handle_delete,
            "6": self._handle_search,
            "7": self._handle_filter,
            "8": self._handle_sort,
            "9": self._handle_exit,
        }
        handler = handlers.get(choice)
        if handler is None:
            print("\nInvalid option. Please choose 1-9.")
            return
        handler()

    def _handle_add(self) -> None:
        try:
            title = input("Title: ").strip()
            if not title:
                print("\nError: Title cannot be empty.")
                return

            priority_input = input("Priority (high/medium/low) [medium]: ").strip()
            priority = priority_input if priority_input else "medium"

            tags_input = input("Tags (comma-separated) [none]: ").strip()
            tags = [t.strip() for t in tags_input.split(",") if t.strip()] if tags_input else []

            due_date_input = input("Due date (YYYY-MM-DD) [none]: ").strip()
            due_date = due_date_input if due_date_input else None

            todo = self._service.add_todo(
                title=title,
                priority=priority,
                tags=tags,
                due_date=due_date,
            )
            print(f"\nTodo added successfully:")
            print(format_todo_detail(todo))
        except ValueError as e:
            print(f"\nError: {e}")

    def _handle_view_all(self) -> None:
        todos = self._service.get_all_todos()
        print()
        print(format_todo_list(todos))

    def _handle_update(self) -> None:
        try:
            id_input = input("Todo ID to update: ").strip()
            if not id_input:
                print("\nError: Please enter a valid ID.")
                return
            todo_id = int(id_input)

            print("(Press Enter to skip any field)")

            title_input = input("New title [skip]: ").strip()
            title = title_input if title_input else None

            priority_input = input("New priority (high/medium/low) [skip]: ").strip()
            priority = priority_input if priority_input else None

            tags_input = input("New tags (comma-separated) [skip]: ").strip()
            if tags_input:
                tags = [t.strip() for t in tags_input.split(",") if t.strip()]
            else:
                tags = None

            due_date_input = input("New due date (YYYY-MM-DD) [skip]: ").strip()
            if due_date_input:
                due_date = due_date_input
            else:
                due_date = None

            kwargs = {}
            if title is not None:
                kwargs["title"] = title
            if priority is not None:
                kwargs["priority"] = priority
            if tags is not None:
                kwargs["tags"] = tags
            if due_date is not None:
                kwargs["due_date"] = due_date

            if not kwargs:
                print("\nNo changes specified.")
                return

            updated = self._service.update_todo(todo_id, **kwargs)
            print(f"\nTodo updated successfully:")
            print(format_todo_detail(updated))
        except ValueError as e:
            if "invalid literal" in str(e).lower():
                print("\nError: Please enter a valid numeric ID.")
            else:
                print(f"\nError: {e}")
        except KeyError as e:
            print(f"\nError: {e}")

    def _handle_complete(self) -> None:
        try:
            id_input = input("Todo ID to complete: ").strip()
            if not id_input:
                print("\nError: Please enter a valid ID.")
                return
            todo_id = int(id_input)
            completed = self._service.complete_todo(todo_id)
            print(f"\nTodo completed successfully:")
            print(format_todo_detail(completed))
        except ValueError as e:
            if "invalid literal" in str(e).lower():
                print("\nError: Please enter a valid numeric ID.")
            else:
                print(f"\nError: {e}")
        except KeyError as e:
            print(f"\nError: {e}")

    def _handle_delete(self) -> None:
        try:
            id_input = input("Todo ID to delete: ").strip()
            if not id_input:
                print("\nError: Please enter a valid ID.")
                return
            todo_id = int(id_input)
            deleted = self._service.delete_todo(todo_id)
            print(f"\nTodo deleted successfully:")
            print(format_todo_detail(deleted))
        except ValueError:
            print("\nError: Please enter a valid numeric ID.")
        except KeyError as e:
            print(f"\nError: {e}")

    def _handle_search(self) -> None:
        keyword = input("Search keyword: ").strip()
        results = self._service.search_todos(keyword)
        print()
        if results:
            print(f"Found {len(results)} result(s):")
            print(format_todo_list(results))
        else:
            print("No results found.")

    def _handle_filter(self) -> None:
        try:
            print("(Press Enter to skip any filter)")
            status = input("Filter by status (pending/completed) [skip]: ").strip() or None
            priority = input("Filter by priority (high/medium/low) [skip]: ").strip() or None
            tag = input("Filter by tag [skip]: ").strip() or None

            results = self._service.filter_todos(
                status=status,
                priority=priority,
                tag=tag,
            )
            print()
            if results:
                print(f"Found {len(results)} result(s):")
                print(format_todo_list(results))
            else:
                print("No todos found matching the criteria.")
        except ValueError as e:
            print(f"\nError: {e}")

    def _handle_sort(self) -> None:
        try:
            print("Sort options: due_date, priority, title")
            sort_by = input("Sort by: ").strip()
            if not sort_by:
                print("\nError: Please specify a sort field.")
                return

            direction = input("Direction (asc/desc) [asc]: ").strip().lower()
            ascending = direction != "desc"

            apply_filter = input("Apply filters first? (y/n) [n]: ").strip().lower()
            if apply_filter == "y":
                print("(Press Enter to skip any filter)")
                status = input("Filter by status (pending/completed) [skip]: ").strip() or None
                priority = input("Filter by priority (high/medium/low) [skip]: ").strip() or None
                tag = input("Filter by tag [skip]: ").strip() or None
                todos = self._service.filter_todos(
                    status=status,
                    priority=priority,
                    tag=tag,
                )
            else:
                todos = self._service.get_all_todos()

            if not todos:
                print("\nNo todos to sort.")
                return

            sorted_todos = self._service.sort_todos(todos, sort_by, ascending)
            print()
            print(format_todo_list(sorted_todos))
        except ValueError as e:
            print(f"\nError: {e}")

    def _handle_exit(self) -> None:
        print("\nGoodbye!")
        self._running = False
