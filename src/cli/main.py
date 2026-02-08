from src.cli.menu import Menu
from src.services.todo_repository import TodoRepository
from src.services.todo_service import TodoService


def main() -> None:
    repository = TodoRepository()
    service = TodoService(repository)
    menu = Menu(service)
    menu.run()


if __name__ == "__main__":
    main()
