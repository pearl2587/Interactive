Task: Practical 5, section 0 group markdown file for session 3.

I worked on lab_week_3.py and to_do_week_3.py as contribution to the group work.

In lab_week_3.py I put the repeated bits into functions.

greet_user prints the first name, last name and university. university="UWS" means if I leave that argument out it uses UWS. greet_user("Sara", "Ahmed") does that. The second call passes "UWS Ayr". The third one names the arguments, so I can put last_name first.

greet_friends takes a list and prints hello for each name. I called it with John, Jane and Jack, then with Priya and Tom.

add_numbers(7, 8) returns 15. add_and_multiply_numbers returns the sum and the product, 15 and 56, and I unpacked those into added and multiplied.

calculate_tax returns income * tax_rate. 50000 at 0.2 is 10000.0. I also tried 22000 at 0.1, 61000 at 0.4 and 125140 at 0.45.

compound_interest checks the rate and the years first. If the rate is not between 0 and 1 it prints a message and returns None. Same if the years are negative. When the numbers are ok it does principal * (1 + interest_rate) ** year and prints each year after year 0. It returns int of the last amount. compound_interest(1000, 5, 0.03) prints 1159.27 for year 5, and int of that is 1159. I used assert to check it equals 1159. That one passes. I also asserted add_numbers(2, 2) == 5, which is wrong, so I caught the AssertionError and printed Assertion failed.

counter = 10 sits outside change_counter. Inside the function I make another counter and set it to 99. The print inside says 99. The print after the call still says 10, because I did not use global.

to_do_week_3.py keeps the tasks in a list. add_task appends what I type. view_tasks prints "Your to-do list is empty." if there is nothing there. Otherwise enumerate starts at 1, so the user sees 1, 2, 3 and not 0. remove_task uses pop(number - 1) because the list itself still starts at 0. If the number is not a real task, or if I type a word, it says that task doesn't exist.

The menu stays in a while True loop until I pick 4, which prints Bye and breaks.

This is what it prints.

```
Hello Sara Ahmed from UWS!
Hello Sara Ahmed from UWS Ayr!
Hello Sara Ahmed from UWS Lanarkshire!
Hello John!
Hello Jane!
Hello Jack!
Hello Priya!
Hello Tom!
15
Sum: 15 Product: 56
Tax on 50000: 10000.0
Tax on 22000 at 0.1 = 2200.0
Tax on 61000 at 0.4 = 24400.0
Tax on 125140 at 0.45 = 56313.0
The total amount of money earned by the investment in year 1 is 1030.0 £
The total amount of money earned by the investment in year 2 is 1060.9 £
The total amount of money earned by the investment in year 3 is 1092.73 £
The total amount of money earned by the investment in year 4 is 1125.51 £
The total amount of money earned by the investment in year 5 is 1159.27 £
Please enter a decimal number between 0 and 1
Please enter a positive number of years
Inside the function: 99
Outside the function: 10
The total amount of money earned by the investment in year 1 is 1030.0 £
The total amount of money earned by the investment in year 2 is 1060.9 £
The total amount of money earned by the investment in year 3 is 1092.73 £
The total amount of money earned by the investment in year 4 is 1125.51 £
The total amount of money earned by the investment in year 5 is 1159.27 £
Assertion failed: 2 + 2 is not 5
Hello, World!
My favorite color is Blue.
The sum is: 8
banana
Good morning!
```

I also ran the to-do menu, added Buy milk, viewed it, then quit.

```
To-Do List Manager
1. Add a task
2. View tasks
3. Remove a task
4. Quit
Enter your choice: 1
What do you need to do? Buy milk
1 - Buy milk
Enter your choice: 4
Bye!
```

I discussed this with Vivian and Carol. We shared insights and finally we were able to generate the working code above.