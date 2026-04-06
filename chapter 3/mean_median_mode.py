# EXAMPLE 1
# Mean (Average)

number = [4,8,6,10,12]
mean = sum(number)/len(number)
print ("Mean:", mean)


# EXAMPLE 2
# Meadian (Middle value)

numbers = [4,8,6,10,12]
numbers.sort()
n = len(numbers)

if n % 2 == 0:
    median = numbers[n//2 ]
else:
    median = (numbers[n//2_1] + numbers[n//2]) / 2
print ("Median:", median)

print("")


# EXAMPLE 3
# Mode (Most Frequent Number)

import statistics


number = [4,8,6,10,12]
mode = statistics.mode(number)
print ("Mode:", mode)




# EXAMPLE 4
# Using Mean, Median, Mode Together

import statistics

number = [4,8,6,10,12]

mean = sum(number)/len(number)
median = statistics.median(number)
mode = statistics.mode(number)

print (f"mean: {mean}, median: {median}, mode: {mode}")





# Classroom Activity

# Activity
#  Give students a list of numbers:

[3, 7, 7, 2, 9, 3, 7]

# Ask them to calculate:
# Mean, Meadian, Mode
# They can do it by hand first, them verify using python


# Mini project
# Mini project: Student Scores Analyzer

# Requirements:
# Ask the user to enter 5 test scores
# Calculate  Mean, Median, Mode
# Display results nicely

import statistics

scores = []

for i in range(5):
    score =int(input(f"Enter score {i + 1}: "))
    scores.append(score)

mean = sum(scores)/len(scores)
median = statistics.median(scores)
mode = statistics.mode(scores)

print (f"mean: {mean}, median: {median}, mode: {mode}")
