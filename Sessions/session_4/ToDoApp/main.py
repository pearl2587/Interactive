import datetime
from tasks import Task
from task_list import TaskList


def propagate_task_list(task_list: TaskList) -> TaskList:

    """Propagates a task list with some sample tasks.

    Args: task_list (TaskList): Task list to propagate.

    Returns: TaskList: The propagated task list.

    """
    task_list.add_task(Task("Buy groceries", datetime.datetime.now() - datetime.timedelta(days=4)))
    task_list.add_task(Task("Do laundry", datetime.datetime.now() - datetime.timedelta(days=-2)))
    task_list.add_task(Task("Clean room", datetime.datetime.now() + datetime.timedelta(days=-1)))
    task_list.add_task(Task("Do homework", datetime.datetime.now() + datetime.timedelta(days=3)))
    task_list.add_task(Task("Walk dog", datetime.datetime.now() + datetime.timedelta(days=5)))
    task_list.add_task(Task("Do dishes", datetime.datetime.now() + datetime.timedelta(days=6)))
    return task_list


def read_date(prompt: str) -> datetime.datetime:
    return datetime.datetime.strptime(input(prompt), "%Y-%m-%d")


def main() -> None:
    task_list = TaskList("Sara")
    # propagate the task list with some sample tasks
    task_list = propagate_task_list(task_list)

    while True:
        print(f"\n{task_list.owner}'s To-Do List Manager")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Remove a task")
        print("4. Edit a task")
        print("5. Mark a task as completed")
        print("6. Quit")
        choice = input("Enter your choice: ")

        if choice == "1":
            title = input("Enter a task: ")
            date_object = read_date("Enter a due date (YYYY-MM-DD): ")
            task_list.add_task(Task(title, date_object))
        elif choice == "2":
            task_list.view_tasks()
        elif choice == "3":
            task_list.remove_task(int(input("Index of the task to remove: ")))
        elif choice == "4":
            ix = int(input("Index of the task to edit: "))
            if ix not in range(len(task_list.tasks)):
                print(f"There is no task number {ix}.")
                continue
            what = input("Change the (t)itle or the (d)ue date? ").lower()
            if what == "t":
                task_list.tasks[ix].change_title(input("New title: "))
            elif what == "d":
                task_list.tasks[ix].change_date_due(read_date("New due date (YYYY-MM-DD): "))
            else:
                print("Please type t or d.")
        elif choice == "5":
            ix = int(input("Index of the task to complete: "))
            if ix in range(len(task_list.tasks)):
                task_list.tasks[ix].mark_completed()
            else:
                print(f"There is no task number {ix}.")
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("That option does not exist, try again.")


if __name__ == "__main__":
    main()