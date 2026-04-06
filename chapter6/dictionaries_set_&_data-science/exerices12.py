def add_items(s,items):
    s.add(items)
    return s

print(add_items({1,2},3))

print()
print()

def remove_items(s,items):
    s.discard(items)
    return s
print(remove_items({1,2},2))