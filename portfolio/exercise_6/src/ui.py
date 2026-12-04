import datetime
from controllers import TaskManagerController


class CommandLineUI:
    def __init__(self, controller: TaskManagerController) -> None:
        self.controller = controller

    def _print_menu(self) -> None:
        print(f"\n{self.controller.owner}'s To-Do List Manager")
        print("1. Add a task")
        print("2. View tasks still to do")
        print("3. View all tasks")
        print("4. Remove a task")
        print("5. Mark a task as completed")
        print("6. Load tasks")
        print("7. Save tasks")
        print("8. Quit")

    def _read_index(self, prompt: str) -> int | None:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please type a whole number.")
            return None

    def _read_priority(self) -> int:
        while True:
            answer = input("Priority (1 = low, 2 = medium, 3 = high): ")
            if answer in ("1", "2", "3"):
                return int(answer)
            print("Please type 1, 2 or 3.")

    def _add(self) -> None:
        title = input("Enter a task: ")
        try:
            date_due = datetime.datetime.strptime(input("Enter a due date (YYYY-MM-DD): "), "%Y-%m-%d")
        except ValueError:
            print("That date is not in the YYYY-MM-DD format, try again.")
            return
        description = input("Add a description (press Enter to skip): ")
        kind = input("Is it a (n)ormal, (r)ecurring or (p)riority task? ").strip().lower()
        if kind == "r":
            try:
                days = int(input("Repeat every how many days? "))
            except ValueError:
                print("The number of days must be a whole number, try again.")
                return
            self.controller.add_new_task(title, date_due, description,
                                        interval=datetime.timedelta(days=days))
        elif kind == "p":
            self.controller.add_new_task(title, date_due, description, priority=self._read_priority())
        else:
            self.controller.add_new_task(title, date_due, description)

    def _show_uncompleted(self) -> None:
        still_to_do = self.controller.get_uncompleted_tasks()
        if not still_to_do:
            print("There is nothing left to do.")
            return
        print("The following tasks are still to be done:")
        for ix, task in self.controller.get_all_tasks():
            if task in still_to_do:
                print(f"{ix}: {task}")

    def _show_all(self) -> None:
        everything = self.controller.get_all_tasks()
        if not everything:
            print("The list is empty.")
        for ix, task in everything:
            print(f"{ix}: {task}")

    def run(self) -> None:
        while True:
            self._print_menu()
            choice = input("Enter your choice: ")

            if choice == "1":
                self._add()
            elif choice == "2":
                self._show_uncompleted()
            elif choice == "3":
                self._show_all()
            elif choice in ("4", "5"):
                ix = self._read_index("Index of the task: ")
                if ix is None:
                    continue
                try:
                    if choice == "4":
                        self.controller.remove_task(ix)
                    else:
                        self.controller.complete_task(ix)
                except IndexError as error:
                    print(f"{error} Please try again.")
            elif choice == "6":
                path = input("Path of the CSV file to load: ")
                try:
                    self.controller.load_tasks(path)
                except FileNotFoundError:
                    print(f"Could not find {path}, try again.")
                else:
                    print(f"Loaded the tasks from {path}.")
            elif choice == "7":
                path = input("Path of the CSV file to save to: ")
                self.controller.save_tasks(path)
                print(f"Saved to {path}.")
            elif choice == "8":
                print("Goodbye!")
                break
            else:
                print("That option does not exist, try again.")
