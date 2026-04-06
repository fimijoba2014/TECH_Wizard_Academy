numbers = []

for i in range(4):
    num =int(input(f"Enter integer {i+1}: "))
    numbers.append(num)

total = sum(numbers)
average = total / len(numbers)

prouduct = 1
for num in numbers:
    prouduct *= num

smallest =min(numbers)
largest = max(numbers)

print("\nResult:")
print("sum:",  total)
print("Average:", average)
print("Prouduct:", prouduct)
print("Smallest:", smallest)
print("Largest:",  largest)

