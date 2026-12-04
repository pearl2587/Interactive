import csv
import datetime
from tasks import Task, RecurringTask

DATE_FORMAT = "%Y-%m-%d"


class TaskTestDAO:
    def __init__(self, storage_path: str) -> None:
        self.storage_path = storage_path

    def get_all_tasks(self) -> list[Task]:
        task_list = [
            Task("Buy groceries", datetime.datetime.now() - datetime.timedelta(days=4)),
            Task("Do laundry", datetime.datetime.now() - datetime.timedelta(days=-2)),
            Task("Clean room", datetime.datetime.now() + datetime.timedelta(days=-1)),
            Task("Do homework", datetime.datetime.now() + datetime.timedelta(days=3)),
            Task("Walk dog", datetime.datetime.now() + datetime.timedelta(days=5)),
            Task("Do dishes", datetime.datetime.now() + datetime.timedelta(days=6))
        ]
        r_task = RecurringTask("Go to the gym", datetime.datetime.now(), datetime.timedelta(days=7))
        r_task.completed_dates.append(datetime.datetime.now() - datetime.timedelta(days=7))
        r_task.completed_dates.append(datetime.datetime.now() - datetime.timedelta(days=14))
        r_task.completed_dates.append(datetime.datetime.now() - datetime.timedelta(days=22))
        r_task.date_created = datetime.datetime.now() - datetime.timedelta(days=28)
        task_list.append(r_task)
        return task_list

    def save_all_tasks(self, tasks: list[Task]) -> None:
        pass


class TaskCsvDAO:
    def __init__(self, storage_path: str) -> None:
        self.storage_path = storage_path
        self.fieldnames = ["title", "type", "date_due", "completed", "interval", "completed_dates",
                           "date_created", "description"]

    def get_all_tasks(self) -> list[Task]:
        task_list = []
        with open(self.storage_path, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                task_type = row["type"]
                task_title = row["title"]
                task_date_due = row["date_due"]
                task_completed = row["completed"]
                task_interval = row["interval"]
                task_date_created = row["date_created"]
                task_completed_dates = row["completed_dates"]
                task_description = row.get("description", "")

                date_due = datetime.datetime.strptime(task_date_due, DATE_FORMAT)
                task: Task
                if task_type == "RecurringTask":
                    days = int(task_interval.split()[0])
                    task = RecurringTask(task_title, date_due, datetime.timedelta(days=days),
                                         task_description)
                    for day in task_completed_dates.split(","):
                        if day:
                            task.completed_dates.append(datetime.datetime.strptime(day, DATE_FORMAT))
                else:
                    task = Task(task_title, date_due, task_description)
                task.completed = task_completed.lower() == "true"
                task.date_created = datetime.datetime.strptime(task_date_created, DATE_FORMAT)
                task_list.append(task)
        return task_list

    def save_all_tasks(self, tasks: list[Task]) -> None:
        with open(self.storage_path, "w", newline='') as file:
            writer = csv.DictWriter(file, fieldnames=self.fieldnames)
            writer.writeheader()
            for task in tasks:
                row = {}
                interval = ""
                completed_dates = ""
                if isinstance(task, RecurringTask):
                    task_type = "RecurringTask"
                    interval = str(task.interval)
                    completed_dates = ",".join(
                        [datetime.datetime.strftime(day, DATE_FORMAT) for day in task.completed_dates])
                else:
                    task_type = "Task"
                row["title"] = task.title
                row["type"] = task_type
                row["date_due"] = datetime.datetime.strftime(task.date_due, DATE_FORMAT)
                row["completed"] = str(task.completed)
                row["interval"] = interval
                row["completed_dates"] = completed_dates
                row["date_created"] = datetime.datetime.strftime(task.date_created, DATE_FORMAT)
                row["description"] = task.description
                writer.writerow(row)
