from controllers import TaskManagerController
from ui import CommandLineUI


def main() -> None:
    controller = TaskManagerController("Sara")
    CommandLineUI(controller).run()


if __name__ == "__main__":
    main()
