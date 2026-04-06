# range (start, stop, step)

for i in range(1, 6):
    print (i)


for i in range(1, 11, 2):
    print (i)


for i in range(1, 0, -1):
    print (i)


# RANGE WITH VARIABLE

start = 2
end = 8

for i in range(start, end):
    print(i)



# Turing range () into a list (Nice Demo)

numbers = list (range(1, 6))
print(numbers)



# Activity 1
# print even number from 2 to 20

for i in range(1, 21, 2):
    print(i)


    # Activity 2
# print number from 5 to 50 in steps of 5

for i in range(5, 51, 5):
    print(i)


# Activity 3
# print number from 10 to 1.

for i in range(10, 0, -1):
    print(i)




# Mini project:Multiplication Table Generator

# Requirements:
# Ask the user for a number
# Display its multiplication table from 1 to 10

number = int(input("Enter a number: "))

for i in range(1, 11):
    print (f"{number}x {i} {number * i}")
