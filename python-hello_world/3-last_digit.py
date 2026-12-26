#!/usr/bin/python3
import random
number = random.randint(-10000, 10000)
k = 1
if number < 0:
    k = -1
    number = -number
last = k*(number % 10)
if last == 0:
    result = "and is 0"
elif last > 5:
    result = "and is greater than 5"
else:
    result = "and is less than 6 and not 0"
print("Last digit of", k*number, "is", k*last, result)
