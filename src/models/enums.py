from enum import Enum


class Priority(Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"

    @property
    def sort_order(self) -> int:
        return {"high": 1, "medium": 2, "low": 3}[self.value]


class Status(Enum):
    PENDING = "pending"
    COMPLETED = "completed"
