# EXAMPLE 1
# simple Example

from decimal import *

price = Decimal("10.50")
tax = Decimal ("2.25")

total = price + tax

print (f"Total amount: {total}")



# EXAMPLE 2
# EXAMPLE: shopping cart

from decimal import Decimal

total = Decimal("0.00")

total = total + Decimal("5.25")
total = total + Decimal("3.75")
total = total + Decimal("1.00")

print (f"Total to pay:# {total}")



# EXAMPLE 3
# Decimal with user intput

from decimal import Decimal

amount = Decimal(input("Enter the amount: "))
balance =Decimal ("100.00")

balance -= amount

print (f"remaining balance: #{balance}")



# EXAMPLE 4
# Formatting Demical output (Nice Touch)

from decimal import Decimal

price = Decimal("12.5")

print (f"price: {price:.2f}")




# EXAMPLE 5
# mini project: simple wallet App

# Requirements:
# start with a balance of #500
# Ask user to enter spending amount
# subtract using Decimal
# Display remining balance

from decimal import Decimal

balance = Decimal ("500.00")
spend = Decimal(input("Enter amount spent: "))

balance -= spend

print (f"Balance left: # {balance:.2f}")
