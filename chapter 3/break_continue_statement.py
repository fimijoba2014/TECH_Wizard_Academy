#Example: stopping Early

for number in range(1,10):
    if number == 5:
        break
    print(number)

print("")


# EXAMPLE 2
# The continue statement
# skip a number

for number in range(1,10):
    if number == 3:
        continue
    print(number)

print("")


# EXAMPLE 3
# using break with a sentinel-controlled loop

while True:
    number =int (input("Enter a number (-1 to stop):"))
    if number == -1:
        break
    print ("you entered: ", number)

# loop step immediately when user enters -1


print("")


# EXAMPLE 4
# using continue in a loop

for i in range(1,6):
    if i % 2 == 0:
        continue
    print (i)

# only odd number are printed
print("=")


# mini project: candy collector
# Requirements:
# loop asking user for candy color
# skip "red" candies
# stop asking if user types "stop" using
# count the candies collected

count = 0

while True:
    candy = input("Enter candy color (or 'stop'): ")
    if candy == 'stop':
        break
    if candy == 'red':
        count += 1

print("Candies collected: ", count)
