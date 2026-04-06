def display_grades(grades):
    for name,score in grades.items():
        print(f'{name}: {score}')
grades = {'sam': 85,'Lily':92}
display_grades(grades)


print()
print()

def show_students(data):
    for student in data.keys():
        print(student)
show_students(grades)