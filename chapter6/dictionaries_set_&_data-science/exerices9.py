def square_dict(n):
    return{x:x*x for x in range(1,n+1)}
print(square_dict(5))

print()
print()

def name_length(names):
    return {name:len(name)for name in names}
print(name_length(['Alex','sam','lilly']))