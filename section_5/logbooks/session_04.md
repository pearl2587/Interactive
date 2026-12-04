Task: Practical 5, section 0 group markdown file for session 4.

I worked on lab_week_4.py and the ToDoApp folder as my contribution to the group work.

In lab_week_4.py a task is a class, not just a string. Task.__init__ stores the title, completed = False, date_created = datetime.datetime.now(), and the due date I pass in.

__str__ is what print(task) uses. An open task looks like "Task: Do Homework [open] due 2026-12-04". mark_completed sets completed to True, and then the same line says done. change_title and change_date_due only replace that one field.

I did not store the date as text. datetime.datetime.strptime(input_date, "%Y-%m-%d") turns something like 2026-12-01 into a datetime.

TaskList("Sara") does owner.upper(), so when I printed the owner I got SARA which is expected. The tasks list starts empty. add_task appends a Task. remove_task deletes by index, and if the index is not in the list it prints "There is no task number" and returns. view_tasks prints the index and the task. The index here starts at 0.

list_options is the menu. It has 6 choices: add, view, remove, edit the title or the due date, mark completed, and quit. Before the menu I put in Do Homework, Do Laundry and Go Shopping, all due now.

This is the result when I viewed the tasks and then quit.

```
SARA
To-Do List Manager
1. Add a task
2. View tasks
3. Remove a task
4. Edit a task
5. Mark a task as completed
6. Quit
Enter your choice: 2
0: Task: Do Homework [open] due 2026-12-04
1: Task: Do Laundry [open] due 2026-12-04
2: Task: Go Shopping [open] due 2026-12-04
Enter your choice: 6
```

I then split the same program the way the practical asks. tasks.py has the Task class. task_list.py has TaskList and imports Task. main.py builds TaskList("Sara") and runs the menu. if __name__ == "__main__" means the menu only starts when I run that file.

propagate_task_list adds six sample tasks so I can open the menu without typing them. In that list, Do laundry uses now - timedelta(days=-2). Taking away a negative number moves the date forward, so that task is due after today. Clean room uses now + timedelta(days=-1), which lands on yesterday.

This is what the ToDoApp prints when I view the tasks. I discussed with Vivian about this and we were able to sort out some execution issues to make the code run properly for me.

```
SARA's To-Do List Manager
1. Add a task
2. View tasks
3. Remove a task
4. Edit a task
5. Mark a task as completed
6. Quit
Enter your choice: 2
0: Task: Buy groceries [open] created 04 Dec 2026, due 30 Nov 2026
1: Task: Do laundry [open] created 04 Dec 2026, due 06 Dec 2026
2: Task: Clean room [open] created 04 Dec 2026, due 03 Dec 2026
3: Task: Do homework [open] created 04 Dec 2026, due 07 Dec 2026
4: Task: Walk dog [open] created 04 Dec 2026, due 09 Dec 2026
5: Task: Do dishes [open] created 04 Dec 2026, due 10 Dec 2026
Enter your choice: 6
Goodbye!
```
