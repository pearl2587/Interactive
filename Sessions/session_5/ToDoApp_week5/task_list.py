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

    def get_task(self, ix: int) -> Task:
        """Look up a task by its position.

        :param ix: zero-based position of the task
        :return: the task stored at that position
        """
        return self.tasks[ix]

    def view_tasks(self) -> None:
        """Print each task next to its index."""
        if not self.tasks:
            print(f"{self.owner} has no tasks yet.")
        for ix, task in enumerate(self.tasks):
            print(f"{ix}: {task}")

    def view_overdue_tasks(self) -> None:
        """Print the unfinished tasks whose due date has already passed."""
        today = datetime.datetime.now()
        overdue = [(ix, task) for ix, task in enumerate(self.tasks)
                   if not task.completed and task.date_due < today]
        if not overdue:
            print("Nothing is overdue.")
        for ix, task in overdue:
            print(f"{ix}: {task}")
