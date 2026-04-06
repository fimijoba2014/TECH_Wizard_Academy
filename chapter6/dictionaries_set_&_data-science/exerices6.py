def class_stats(grades):
    return max(grades.values()),min(grades.values())
print(class_stats(grades))

print()
print()

def get_score(grades,name):
    return grades.get(name,'No record')
print(get_score(grades,'Alex'))