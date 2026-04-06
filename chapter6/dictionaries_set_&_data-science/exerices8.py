def merge_data(a,b):
    a.update(b)
    return a
print(merge_data({'a':1},{'b':2}))

print()
print()

profile ={'name':'Alex'}
details ={'age':19,'grade':'A'}
print(merge_data(profile,details))