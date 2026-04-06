students = {}
n = int (input("How many students?"))
for i in range (n):
    name = input("student name:")
    grade = float(input("Grade:"))
    students[name] = grade

for name, grade in students. items():
    print(name, ":", grade)

average = sum(students.values ()) 
len(students)
print("class Average:", average)