def add_students(grades, names,scores):
    grades[names] = scores

add_student(grades,'Alex,'88)
print(grades)

print()
print()

def remove_students(grades, names,):
    return grades.pop(name,'studentnot found')

print(remove_student(grades,'sam'))