import datetime
from tasks import Task


class TaskList:

    def __init__(self, owner: str) -> None:
        self.owner = owner.upper()
        self.tasks: list[Task] = []

    @property
    def uncompleted_tasks(self) -> list[Task]:
        return [task for task in self.tasks if not task.completed]

    def add_task(self, task: Task) -> None:
        self.tasks.append(task)

    def remove_task(self, ix: int) -> None:
        if ix not in range(len(self.tasks)):
            print(f"There is no task number {ix}.")
            return
        del self.tasks[ix]

    def get_task(self, ix: int) -> Task:
        return self.tasks[ix]

    def check_task_index(self, ix: int) -> bool:
        return 0 <= ix < len(self.tasks)

    def view_tasks(self) -> None:
        to_do = self.uncompleted_tasks
        if not to_do:
            print(f"{self.owner} has nothing left to do.")
            return
        print("The following tasks are still to be done:")
        for task in to_do:
            ix = self.tasks.index(task)
            print(f"{ix}: {task}")

    def view_overdue_tasks(self) -> None:
        today = datetime.datetime.now()
        overdue = [(ix, task) for ix, task in enumerate(self.tasks)
                   if not task.completed and task.date_due < today]
        if not overdue:
            print("Nothing is overdue.")
        for ix, task in overdue:
            print(f"{ix}: {task}")
