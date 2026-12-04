import datetime


class Task:
    def __init__(self, title: str, date_due: datetime.datetime) -> None:
        self.title = title
        self.completed = False
        self.date_created = datetime.datetime.now()
        self.date_due = date_due

    def __str__(self) -> str:
        status = "done" if self.completed else "open"
        return f"Task: {self.title} [{status}] due {self.date_due:%Y-%m-%d}"

    def mark_completed(self) -> None:
        self.completed = True

    def change_title(self, new_title: str) -> None:
        self.title = new_title

    def change_date_due(self, date_due: datetime.datetime) -> None:
        self.date_due = date_due


class TaskList:
    def __init__(self, owner: str) -> None:
        self.owner = owner.upper()
        self.tasks: list[Task] = []

    def add_task(self, task: Task) -> None:
        self.tasks.append(task)

    def remove_task(self, ix: int) -> None:
        if ix not in range(len(self.tasks)):
            print(f"There is no task number {ix}.")
            return
        del self.tasks[ix]

    def view_tasks(self) -> None:
        if not self.tasks:
            print(f"{self.owner} has no tasks yet.")
        for ix, task in enumerate(self.tasks):
            print(f"{ix}: {task}")

    def list_options(self) -> None:
        while True:
            print("To-Do List Manager")
            print("1. Add a task")
            print("2. View tasks")
            print("3. Remove a task")
            print("4. Edit a task")
            print("5. Mark a task as completed")
            print("6. Quit")
            choice = input("Enter your choice:")

            if choice == "1":
                title = input("Enter a task: ")
                input_date = input("Enter a due date (YYYY-MM-DD): ")
                date_object = datetime.datetime.strptime(input_date, "%Y-%m-%d")
                task = Task(title, date_object)
                self.add_task(task)
            elif choice == "2":
                self.view_tasks()
            elif choice == "3":
                ix = int(input("Enter the index of the task to remove: "))
                self.remove_task(ix)
            elif choice == "4":
                ix = int(input("Enter the index of the task to edit: "))
                if ix not in range(len(self.tasks)):
                    print(f"There is no task number {ix}.")
                    continue
                what = input("Change the (t)itle or the (d)ue date? ").lower()
                if what == "t":
                    self.tasks[ix].change_title(input("Enter a new title: "))
                elif what == "d":
                    input_date = input("Enter a due date (YYYY-MM-DD): ")
                    self.tasks[ix].change_date_due(datetime.datetime.strptime(input_date, "%Y-%m-%d"))
                else:
                    print("That option does not exist, try again.")
            elif choice == "5":
                ix = int(input("Enter the index of the task to complete: "))
                if ix in range(len(self.tasks)):
                    self.tasks[ix].mark_completed()
                else:
                    print(f"There is no task number {ix}.")
            elif choice == "6":
                break
            else:
                print("That option does not exist, try again.")


if __name__ == "__main__":
    my_task_list = TaskList("Sara")
    my_task_list.tasks = [
        Task("Do Homework", datetime.datetime.now()),
        Task("Do Laundry", datetime.datetime.now()),
        Task("Go Shopping", datetime.datetime.now()),
    ]
    print(my_task_list.owner)
    my_task_list.list_options()
