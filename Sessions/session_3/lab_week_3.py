def greet_user(first_name, last_name, university="UWS"):
    print(f"Hello {first_name} {last_name} from {university}!")


greet_user("Sara", "Ahmed")
greet_user("Sara", "Ahmed", "UWS Ayr")
greet_user(last_name="Ahmed", first_name="Sara", university="UWS Lanarkshire")


def greet_friends(names):
    for name in names:
        print("Hello " + name + "!")


friend_list = ["John", "Jane", "Jack"]
greet_friends(friend_list)
greet_friends(["Priya", "Tom"])


def add_numbers(num1, num2):
    return num1 + num2


print(add_numbers(7, 8))


def add_and_multiply_numbers(num1, num2):
    return num1 + num2, num1 * num2


added, multiplied = add_and_multiply_numbers(7, 8)
print("Sum:", added, "Product:", multiplied)


def calculate_tax(income, tax_rate):
    tax_amount = income * tax_rate
    return tax_amount


print("Tax on 50000:", calculate_tax(50000, 0.2))
for income, tax_rate in [(22000, 0.1), (61000, 0.4), (125140, 0.45)]:
    print("Tax on", income, "at", tax_rate, "=", calculate_tax(income, tax_rate))


def compound_interest(principal, duration, interest_rate):
    if interest_rate < 0 or interest_rate > 1:
        print("Please enter a decimal number between 0 and 1")
        return None
    if duration < 0:
        print("Please enter a positive number of years")
        return None
    total_for_the_year = principal
    for year in range(duration + 1):
        total_for_the_year = principal * (1 + interest_rate) ** year
        if year > 0:
            print(f"The total amount of money earned by the investment in year {year} is {round(total_for_the_year, 2)} £")
    return int(total_for_the_year)


compound_interest(1000, 5, 0.03)
compound_interest(1000, 5, 1.5)
compound_interest(1000, -2, 0.03)

counter = 10


def change_counter():
    counter = 99
    print("Inside the function:", counter)


change_counter()
print("Outside the function:", counter)

assert compound_interest(1000, 5, 0.03) == 1159

assert len(friend_list) == 3, "the friend list should have three names"
try:
    assert add_numbers(2, 2) == 5, "2 + 2 is not 5"
except AssertionError as problem:
    print("Assertion failed:", problem)

print("Hello, World!")

favorite_color = "Blue."
print("My favorite color is", favorite_color)

number1 = int("5")
number2 = 3
result = number1 + number2
print("The sum is:", result)

fruits = ["apple", "banana", "cherry"]
print(fruits[1])

time = 11
if time < 12:
    print("Good morning!")