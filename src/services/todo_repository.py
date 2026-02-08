from src.models.todo import Todo


class TodoRepository:
    def __init__(self) -> None:
        self._todos: dict[int, Todo] = {}
        self._next_id: int = 1

    def add(self, todo: Todo) -> Todo:
        todo.id = self._next_id
        self._todos[self._next_id] = todo
        self._next_id += 1
        return todo

    def get_by_id(self, todo_id: int) -> Todo:
        if todo_id not in self._todos:
            raise KeyError(f"Todo with ID {todo_id} not found")
        return self._todos[todo_id]

    def get_all(self) -> list[Todo]:
        return list(self._todos.values())

    def update(self, todo: Todo) -> Todo:
        if todo.id not in self._todos:
            raise KeyError(f"Todo with ID {todo.id} not found")
        self._todos[todo.id] = todo
        return todo

    def delete(self, todo_id: int) -> Todo:
        if todo_id not in self._todos:
            raise KeyError(f"Todo with ID {todo_id} not found")
        return self._todos.pop(todo_id)
