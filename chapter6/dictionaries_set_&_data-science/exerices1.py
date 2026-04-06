def create_student(name,age,course):
    return {'name':name,'age':age,'course':course}
student = create_student('Alex',19,'computer science')
print(student)

print()
print()
def create_scores():
    return dict(math=85,english=90,physics=78)

scores = create_scores()
print(scores)