from dataclasses import dataclass, field
from datetime import date, datetime

from src.models.enums import Priority, Status


@dataclass
class Todo:
    id: int
    title: str
    status: Status = Status.PENDING
    priority: Priority = Priority.MEDIUM
    tags: list[str] = field(default_factory=list)
    due_date: date | None = None
    created_at: datetime = field(default_factory=datetime.now)
