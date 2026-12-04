import datetime
from tasks import Task


class TaskList:
    """Holds every task that belongs to one owner."""

    def __init__(self, owner: str) -> None:
        self.owner = owner.upper()
        self.tasks: list[Task] = []

    def add_task(self, task: Task) -> None:
        """Put a task at the end of the list.

        :param task: the task to store
        """
        self.tasks.append(task)

    def remove_task(self, ix: int) -> None:
        """Delete the task stored at a position.

        :param ix: zero-based position of the task
        """
        if ix not in range(len(self.tasks)):
            print(f"There is no task number {ix}.")
            return
        del self.tasks[ix]

    def view_tasks(self) -> None:
        """Print each task next to its index."""
        if not self.tasks:
            print(f"{self.owner} has no tasks yet.")
        for ix, task in enumerate(self.tasks):
            print(f"{ix}: {task}")
