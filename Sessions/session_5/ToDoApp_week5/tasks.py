import datetime


class Task:
    """A single item on a to-do list."""

    def __init__(self, title: str, date_due: datetime.datetime, description: str = "") -> None:
        self.title = title
        self.completed = False
        self.date_created = datetime.datetime.now()
        self.date_due = date_due
        self.description = description

    def __str__(self) -> str:
        status = "done" if self.completed else "open"
        details = f" - {self.description}" if self.description else ""
        return (
            f"Task: {self.title}{details} [{status}] "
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

    def change_description(self, description: str) -> None:
        """Replace the optional description of the task.

        :param description: the new description, may be empty
        """
        self.description = description


class RecurringTask(Task):
    """A task that comes back after a fixed interval once it is done."""

    def __init__(self, title: str, date_due: datetime.datetime,
                 interval: datetime.timedelta, description: str = "") -> None:
        super().__init__(title, date_due, description)
        self.interval = interval
        self.completed_dates: list[datetime.datetime] = []

    def _compute_next_due_date(self) -> datetime.datetime:
        """Work out when the task is due next.

        :return: the current due date moved on by one interval
        """
        return self.date_due + self.interval

    def mark_completed(self) -> None:
        """Record today as a completion and roll the due date forward."""
        self.completed_dates.append(datetime.datetime.now())
        self.date_due = self._compute_next_due_date()

    def __str__(self) -> str:
        history = ", ".join(f"{day:%d %b}" for day in self.completed_dates) or "never"
        return (
            f"{self.title}{f' - {self.description}' if self.description else ''} - Recurring every {self.interval.days} days "
            f"(created {self.date_created:%d %b %Y}, due {self.date_due:%d %b %Y}, "
            f"completed: {history})"
        )
