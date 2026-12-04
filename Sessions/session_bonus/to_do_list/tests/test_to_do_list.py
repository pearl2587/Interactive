from src.to_do_list import main, tasks

ADD, VIEW, REMOVE, QUIT = "1", "2", "3", "4"
INVALID_CHOICES = ["9", "x", ""]


def run_with(monkeypatch, answers):
    replies = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _: next(replies))
    main()


def test_main_choice_1_add_task(monkeypatch):
    tasks.clear()
    run_with(monkeypatch, [ADD, "Book eye test", QUIT])
    assert "Book eye test" in tasks


def test_main_choice_2_view_tasks(monkeypatch, capsys):
    tasks.clear()
    tasks.extend(["Task 1", "Task 2"])
    run_with(monkeypatch, [VIEW, QUIT])
    captured = capsys.readouterr()
    assert "Task 1" in captured.out
    assert "Task 2" in captured.out
    assert "Total tasks: 2" in captured.out


def test_main_choice_3_remove_tasks(monkeypatch):
    tasks.clear()
    tasks.extend(["Task 1", "Task 2"])
    run_with(monkeypatch, [REMOVE, "2", QUIT])
    assert tasks == ["Task 1"]


def test_remove_task_that_does_not_exist(monkeypatch, capsys):
    tasks.clear()
    tasks.append("Task 1")
    run_with(monkeypatch, [REMOVE, "5", QUIT])
    assert tasks == ["Task 1"]
    assert "Invalid task number." in capsys.readouterr().out


def test_invalid_choice_does_not_fail(monkeypatch, capsys):
    tasks.clear()
    run_with(monkeypatch, INVALID_CHOICES + [QUIT])
    output = capsys.readouterr().out
    assert output.count("Invalid choice. Please try again.") == len(INVALID_CHOICES)
    assert "Goodbye!" in output
