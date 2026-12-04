import datetime
from tasks import Task, RecurringTask
from task_list import TaskList


def propagate_task_list(task_list: TaskList) -> TaskList:
    """Propagates a task list with some sample tasks.

    :param task_list: task list to propagate
    :return: the propagated task list
    """
    task_list.add_task(Task("Buy groceries", datetime.datetime.now() - datetime.timedelta(days=4)))
    task_list.add_task(Task("Do laundry", datetime.datetime.now() - datetime.timedelta(days=-2)))
    task_list.add_task(Task("Clean room", datetime.datetime.now() + datetime.timedelta(days=-1)))
    task_list.add_task(Task("Do homework", datetime.datetime.now() + datetime.timedelta(days=3)))
    task_list.add_task(Task("Walk dog", datetime.datetime.now() + datetime.timedelta(days=5)))
    task_list.add_task(Task("Do dishes", datetime.datetime.now() + datetime.timedelta(days=6)))

    r_task = RecurringTask("Go to the gym", datetime.datetime.now(), datetime.timedelta(days=7))
    r_task.completed_dates.append(datetime.datetime.now() - datetime.timedelta(days=7))
    r_task.completed_dates.append(datetime.datetime.now() - datetime.timedelta(days=14))
    r_task.completed_dates.append(datetime.datetime.now() - datetime.timedelta(days=22))
    r_task.date_created = datetime.datetime.now() - datetime.timedelta(days=28)
    task_list.add_task(r_task)
    return task_list


def read_date(prompt: str) -> datetime.datetime:
    return datetime.datetime.strptime(input(prompt), "%Y-%m-%d")


def main() -> None:
    task_list = TaskList("Sara")
    task_list = propagate_task_list(task_list)

    while True:
        print(f"\n{task_list.owner}'s To-Do List Manager")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Remove a task")
        print("4. Edit a task")
        print("5. Mark a task as completed")
        print("6. View overdue tasks")
        print("7. Quit")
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
            print("Goodbye!")
            break
        else:
            print("That option does not exist, try again.")


if __name__ == "__main__":
    main()
