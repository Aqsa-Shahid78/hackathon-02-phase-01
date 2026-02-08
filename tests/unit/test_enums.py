from src.models.enums import Priority, Status


class TestPriority:
    def test_values(self):
        assert Priority.HIGH.value == "high"
        assert Priority.MEDIUM.value == "medium"
        assert Priority.LOW.value == "low"

    def test_sort_order(self):
        assert Priority.HIGH.sort_order == 1
        assert Priority.MEDIUM.sort_order == 2
        assert Priority.LOW.sort_order == 3

    def test_sort_order_ordering(self):
        priorities = [Priority.LOW, Priority.HIGH, Priority.MEDIUM]
        sorted_priorities = sorted(priorities, key=lambda p: p.sort_order)
        assert sorted_priorities == [Priority.HIGH, Priority.MEDIUM, Priority.LOW]

    def test_from_string(self):
        assert Priority("high") == Priority.HIGH
        assert Priority("medium") == Priority.MEDIUM
        assert Priority("low") == Priority.LOW


class TestStatus:
    def test_values(self):
        assert Status.PENDING.value == "pending"
        assert Status.COMPLETED.value == "completed"

    def test_from_string(self):
        assert Status("pending") == Status.PENDING
        assert Status("completed") == Status.COMPLETED
