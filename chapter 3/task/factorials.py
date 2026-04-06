# Using a loop

number =int(input("Enter a non-negative integer: "))

if number < 0:
    print("Error:Number must be non-negative")
else:
    factorial = 1
    for i in range(1,number+1):
        factorial *= i

print(f"The factorial of {number} is {factorial}")

print("")
print("")


# Using Recursion

def factorial(num):
    if num == 0:
        return 1
    else:
        return num * factorial(num-1)
num = int(input("Enter a non-negative integer: "))
if number < 0:
    print("Error:Number must be non-negative")
else:
 print(f"The factorial of {number}  is {factorial(number)}")
 print("")



# Mini project:Factorial Explorer & probability calculator
# prjocet objective

# students will create a python program that :
# computer factorial for any non-negative integer.
# Explores very large numbers and understands rapid growth of factorials.
# computer loop-based vs recursion-based factorial performance.
# Appiles factorial to solve probility/combinatorics (e.g., combinations).

import time

# --- loop-based factorial
def factorical_loop(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# --- Recursive factorial ---
def factorial_loop(n):
    if n == 0:
        return 1
    return n * factorial_loop(n-1)

# --- combiantion function using factorial ---
# def combination(n,  k,  factorial_func):