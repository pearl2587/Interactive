import datetime


class Task:
    """A single item on a to-do list."""

    def __init__(self, title: str, date_due: datetime.datetime) -> None:
        self.title = title
        self.completed = False
        self.date_created = datetime.datetime.now()
        self.date_due = date_due

    def __str__(self) -> str:
        status = "done" if self.completed else "open"
        return (
            f"Task: {self.title} [{status}] "
            f"created {self.date_created:%d %b %Y}, due {self.date_due:%d %b %Y}"
        )

    def mark_completed(self) -> None:
        """Set the task as completed."""
        self.completed = True

    def change_title(self, new_title: str) -> None:
        """Replace the title of the task.

        :param new_title: the title to use from now on
        """
        self.title = new_title

    def change_date_due(self, date_due: datetime.datetime) -> None:
        """Move the task to a different due date.

        :param date_due: the new due date
        """
        self.date_due = date_due
