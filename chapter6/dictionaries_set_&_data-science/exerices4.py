def list_students(grades):
    return list(grades.keys())

print(list_students(grades))

print()
print()
def calculating_average(grades):
    return sum(grades.values()) / len(grades)

print(calculate_average(grades))