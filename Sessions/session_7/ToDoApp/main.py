import datetime
from tasks import Task, RecurringTask
from task_list import TaskList
from dao import TaskCsvDAO


def read_date(prompt: str) -> datetime.datetime:
    return datetime.datetime.strptime(input(prompt), "%Y-%m-%d")


def main() -> None:
    task_list = TaskList("Sara")

    while True:
        print(f"\n{task_list.owner}'s To-Do List Manager")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Remove a task")
        print("4. Edit a task")
        print("5. Mark a task as completed")
        print("6. View overdue tasks")
        print("7. Load tasks")
        print("8. Save tasks")
        print("9. Quit")
        choice = input("Enter your choice: ")

        if choice == "1":
            title = input("Enter a task: ")
            date_object = read_date("Enter a due date (YYYY-MM-DD): ")
            description = input("Add a description (press Enter to skip): ")
            kind = input("Should this task repeat? (yes/no): ").strip().lower()
            if kind in ("y", "yes"):
                interval = input("Repeat every how many days? ")
                gap = datetime.timedelta(days=int(interval))
                task_list.add_task(RecurringTask(title, date_object, gap, description))
            else:
                task_list.add_task(Task(title, date_object, description))
        elif choice == "2":
            task_list.view_tasks()
        elif choice == "3":
            task_list.remove_task(int(input("Index of the task to remove: ")))
        elif choice == "4":
            ix = int(input("Index of the task to edit: "))
            if ix not in range(len(task_list.tasks)):
                print(f"There is no task number {ix}.")
                continue
            task = task_list.get_task(ix)
            what = input("Change the (t)itle, (d)ue date or de(s)cription? ").lower()
            if what == "t":
                task.change_title(input("New title: "))
            elif what == "d":
                task.change_date_due(read_date("New due date (YYYY-MM-DD): "))
            elif what == "s":
                task.change_description(input("New description: "))
            else:
                print("Please type t, d or s.")
        elif choice == "5":
            ix = int(input("Index of the task to complete: "))
            if ix in range(len(task_list.tasks)):
                task_list.get_task(ix).mark_completed()
            else:
                print(f"There is no task number {ix}.")
        elif choice == "6":
            task_list.view_overdue_tasks()
        elif choice == "7":
            path = input("Path of the CSV file to load: ")
            try:
                loaded = TaskCsvDAO(path).get_all_tasks()
            except FileNotFoundError:
                print(f"Could not find {path}.")
                continue
            for task in loaded:
                task_list.add_task(task)
            print(f"{len(loaded)} tasks loaded.")
        elif choice == "8":
            path = input("Path of the CSV file to save to: ")
            TaskCsvDAO(path).save_all_tasks(task_list.tasks)
            print(f"{len(task_list.tasks)} tasks saved to {path}.")
        elif choice == "9":
            print("Goodbye!")
            break
        else:
            print("That option does not exist, try again.")


if __name__ == "__main__":
    main()
