from abc import ABC, abstractmethod
from random import randint

a = 5
b = 10
print("Before swapping:", (a, b))
(a, b) = (b, a)
print("After swapping:", (a, b))

set1 = {"Tom", "Jerry", "Hewey", "Dewey", "Louie"}
set2 = {"Tom", "Garfield", "Snoopy", "Hewey", "Dewey"}
in_both = set1.intersection(set2)
print("Names in both sets:", in_both)


def histogram(values):
    counts = {}
    for value in values:
        if value in counts:
            counts[value] += 1
        else:
            counts[value] = 1
    return counts


my_list = [1, 2, 3, 1, 2, 3, 4]
assert histogram(my_list) == {1: 2, 2: 2, 3: 2, 4: 1}
print("Histogram of", my_list, "=", histogram(my_list))


class Dice(ABC):
    def __init__(self) -> None:
        self.face = None

    @abstractmethod
    def roll(self) -> int:
        pass


class SixSidedDice(Dice):
    def roll(self) -> int:
        self.face = randint(1, 6)
        return self.face


class TenSidedDice(Dice):
    def roll(self) -> int:
        self.face = randint(1, 10)
        return self.face


six_sided = SixSidedDice()
six_rolls = []
for _ in range(1000):
    six_rolls.append(six_sided.roll())
print(histogram(six_rolls))

ten_sided = TenSidedDice()
ten_rolls = []
for _ in range(1000):
    ten_rolls.append(ten_sided.roll())
print(histogram(ten_rolls))
