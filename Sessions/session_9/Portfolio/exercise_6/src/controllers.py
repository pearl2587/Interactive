import datetime
from tasks import Task, TaskFactory
from task_list import TaskList
from dao import TaskCsvDAO


class TaskManagerController:
    def __init__(self, owner: str) -> None:
        self.owner = owner
        self.task_list = TaskList(owner)

    def _require_task(self, ix: int) -> None:
        if not self.task_list.check_task_index(ix):
            raise IndexError(f"There is no task number {ix}.")

    def add_task(self, task: Task) -> None:
        self.task_list.add_task(task)

    def add_new_task(self, title: str, date_due: datetime.datetime, description: str = "",
                     interval: datetime.timedelta | None = None, priority: int | None = None) -> None:
        if interval is not None:
            task = TaskFactory.create_task(title, date_due, interval=interval, description=description)
        elif priority is not None:
            task = TaskFactory.create_task(title, date_due, priority=priority, description=description)
        else:
            task = TaskFactory.create_task(title, date_due, description=description)
        self.add_task(task)

    def complete_task(self, ix: int) -> None:
        self._require_task(ix)
        self.task_list.get_task(ix).mark_completed()

    def get_all_tasks(self) -> list[list[int | Task]]:
        return [[ix, task] for ix, task in enumerate(self.task_list.tasks)]

    def get_uncompleted_tasks(self) -> list[Task]:
        return self.task_list.uncompleted_tasks

    def load_tasks(self, path: str) -> None:
        for task in TaskCsvDAO(path).get_all_tasks():
            self.task_list.add_task(task)

    def remove_task(self, ix: int) -> None:
        self._require_task(ix)
        self.task_list.remove_task(ix)

    def save_tasks(self, path: str) -> None:
        TaskCsvDAO(path).save_all_tasks(self.task_list.tasks)
