tasks = []


def add_task(task_list, task):
    task_list.append(task)


def view_tasks(task_list):
    if not task_list:
        print("Your to-do list is empty.")
    for number, task in enumerate(task_list, start=1):
        print(number, "-", task)


def remove_task(task_list, number):
    if number < 1 or number > len(task_list):
        print("Task", number, "doesn't exist.")
        return
    removed = task_list.pop(number - 1)
    print("Removed:", removed)


while True:
    print("To-Do List Manager")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Remove a task")
    print("4. Quit")
    choice = input("Enter your choice: ")

    if choice == "1":
        add_task(tasks, input("What do you need to do? "))
    elif choice == "2":
        view_tasks(tasks)
    elif choice == "3":
        entry = input("Number of the task to remove: ")
        if entry.isdigit():
            remove_task(tasks, int(entry))
        else:
            print("Task", entry, "doesn't exist.")
    elif choice == "4":
        print("Bye!")
        break
    else:
        print("Invalid choice. Please try again.")
