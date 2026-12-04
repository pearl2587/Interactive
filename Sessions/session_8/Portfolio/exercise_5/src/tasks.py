import datetime
from typing import Any


class Task:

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
        self.completed = True

    def change_title(self, new_title: str) -> None:
        self.title = new_title

    def change_date_due(self, date_due: datetime.datetime) -> None:
        self.date_due = date_due

    def change_description(self, description: str) -> None:
        self.description = description


class RecurringTask(Task):

    def __init__(self, title: str, date_due: datetime.datetime,
                 interval: datetime.timedelta, description: str = "") -> None:
        super().__init__(title, date_due, description)
        self.interval = interval
        self.completed_dates: list[datetime.datetime] = []

    def _compute_next_due_date(self) -> datetime.datetime:
        return self.date_due + self.interval

    def mark_completed(self) -> None:
        self.completed_dates.append(datetime.datetime.now())
        self.date_due = self._compute_next_due_date()

    def __str__(self) -> str:
        history = ", ".join(f"{day:%d %b}" for day in self.completed_dates) or "never"
        details = f" - {self.description}" if self.description else ""
        return (
            f"{self.title}{details} - Recurring every {self.interval.days} days "
            f"(created {self.date_created:%d %b %Y}, due {self.date_due:%d %b %Y}, "
            f"completed: {history})"
        )


class TaskFactory:
    @staticmethod
    def create_task(title: str, date: datetime.datetime, **kwargs: Any) -> Task:
        description = kwargs.get("description", "")
        if "interval" in kwargs:
            return RecurringTask(title, date, kwargs["interval"], description)
        else:
            return Task(title, date, description)
