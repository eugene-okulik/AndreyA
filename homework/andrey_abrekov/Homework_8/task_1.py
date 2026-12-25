import random


salary = int(input('What is your salary? '))
bonus = random.choice([True, False])
if bonus:
    total = salary + random.randrange(100, 2000)
else:
    total = salary

print(f"{salary}, {bonus} - '${total}'")
