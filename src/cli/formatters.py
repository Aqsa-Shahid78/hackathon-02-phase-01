from src.models.todo import Todo


def format_todo_detail(todo: Todo) -> str:
    lines = [
        f"  ID:       {todo.id}",
        f"  Title:    {todo.title}",
        f"  Status:   {todo.status.value}",
        f"  Priority: {todo.priority.value}",
        f"  Tags:     {', '.join(todo.tags) if todo.tags else 'None'}",
        f"  Due Date: {todo.due_date.isoformat() if todo.due_date else 'None'}",
        f"  Created:  {todo.created_at.strftime('%Y-%m-%d %H:%M')}",
    ]
    return "\n".join(lines)


def format_todo_list(todos: list[Todo]) -> str:
    if not todos:
        return "No todos found."
    lines = []
    header = f"{'ID':<5} {'Title':<30} {'Status':<12} {'Priority':<10} {'Tags':<20} {'Due Date':<12}"
    lines.append(header)
    lines.append("-" * len(header))
    for todo in todos:
        tags_str = ", ".join(todo.tags) if todo.tags else ""
        due_str = todo.due_date.isoformat() if todo.due_date else ""
        line = f"{todo.id:<5} {todo.title:<30} {todo.status.value:<12} {todo.priority.value:<10} {tags_str:<20} {due_str:<12}"
        lines.append(line)
    return "\n".join(lines)
