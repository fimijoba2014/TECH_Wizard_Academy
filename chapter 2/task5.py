num1 = int(input("Enter a frist integer:"))
num2 = int(input("Enter a second integer:"))
num3 = int(input("Enter a third integer:"))


total_sum = num1 + num2 + num3
average = total_sum / 3
product = num1 * num2 * num3
smallest = min(num1, num2, num3)
largest = max(num1, num2, num3)


print("\nResults:")
print ("sum:",total_sum)
print ("AVERAGE:",average)
print ("product:",product)
print ("Smallest:",smallest)
print ("Largest:",largest)