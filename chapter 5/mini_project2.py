
students = []
["John", 80, 90, 85],
["Mary", 75, 88, 92],
["Alex", 60, 70, 65]

def calculate_average(student):
    grades = student[1:]
    return sum (grades) / len(grades)

for s in students:
    avg = calculate_average(s)
    print(s[0], "Average:", avg)