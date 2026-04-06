stack = []

def add_score(score):
    stack.append(score)

def undo_score():
    if stack:
        stack.pop()
def show_scores():
    print(stack) 

add_score(10)
add_score(20)
undo_score()
show_scores               