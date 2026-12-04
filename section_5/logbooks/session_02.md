Task: Practical 5, section 0 group markdown file for session 2.

I am working on lab_week_2.py as contribution to the group work.

I started with comparisons. is_true = 5 > 4, and that is True. Then x = 3 and I printed x == 4, x != 3, x > 7, x < 1, x >= 9 and x <= 2. All of those came out False.

age = 27. age > 20 and age < 30 is True. age < 18 or age > 60 is False.

For the if, I tried age 19 and age 12. age_group starts as "child", and it only changes to "adult" when age > 18. So 19 is adult and 12 stays child.

Wind speed 30 is the else, so it prints a windy day. 6 is under 10, so it prints a calm day. The grades are 42 failed, 55 passed, 64 good pass, 78 excellent pass. temperature1 is 14 and temperature2 is 22, so it prints that they differ.

city_list starts as Glasgow, London, Edinburgh. city_list[2] is Edinburgh because the count starts at 0. city_list[-2:] is the last two. I used append to add Manchester, and city_list[1] = "Birmingham" to replace London.

colours starts as purple, orange, red. I changed the first one to teal. "red" in colours is true, so it prints that red is in the list. colours[1:3] is orange and red. It does not include the end index.

The while loop sets i = 0 and keeps going while i < 5, and i += 1 each time, so it prints 0 to 4. The for loop prints each city. break stops the loop when i == 3, so only 0, 1 and 2 print. continue skips i == 2.

For even numbers I checked n % 2 == 0 from 1 to 10. For the sum of squares I started at 0 and added n * n for n from 1 to 5. That is 1 + 4 + 9 + 16 + 25, so 55. The countdown starts at 10 and takes 1 away until it is not above 0, then prints Liftoff.

At the end I used int(input(...)) for the age, because input gives text. I typed 21 and it printed that I am an adult. Then float(input(...)) reads the Celsius value. I typed 18.5 and it did the same conversion as session 1.

This is the result below:

```
5 > 4: True
False False False False False False
In range 20-30: True
Either check: False
Not in range: False
The age group is adult
The age group is child
It is a windy day
It is a calm day
Grade 42: You failed
Grade 55: You passed
Grade 64: You got a good pass
Grade 78: You got an excellent pass
The temperatures differ: 14 and 22
Edinburgh
['London', 'Edinburgh']
['Glasgow', 'Birmingham', 'Edinburgh', 'Manchester']
['purple', 'orange', 'red']
orange
['teal', 'orange', 'red']
Number of colours: 3
Red is in the list
['orange', 'red']
while loop: 0
while loop: 1
while loop: 2
while loop: 3
while loop: 4
City: Glasgow
City: Birmingham
City: Edinburgh
City: Manchester
break demo: 0
break demo: 1
break demo: 2
continue demo: 0
continue demo: 1
continue demo: 3
continue demo: 4
Even: 2
Even: 4
Even: 6
Even: 8
Even: 10
Sum of squares: 55
10
9
8
7
6
5
4
3
2
1
Liftoff!
How old are you? 21
You are an adult.
Type a temperature in degrees Celsius: 18.5
Welcome to the Temperature Converter!
The temperature you have entered is 18.5 degree Celsius.
Converted Temperatures:
18.5 degree Celsius is equal to 65.3 Fahrenheit.
18.5 degree Celsius is equal to 291.65 Kelvin.
Thank you for using the Temperature Converter!
```
