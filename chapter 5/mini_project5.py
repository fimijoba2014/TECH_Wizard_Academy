import random
from functools import reduce

numbers = [random. randint(1,100) for i in range (10)]

squared = list(map(lambda x: x**2, numbers))
even = list(filter(lambda x: x % 2 == 0, numbers))
total = reduce(lambda a,b: a+b, numbers)

print("Numbers:", numbers)
print("Squared:", squared)
print("sum:", total)
