def even_set(n):
    return{x for x in range(n) if n % 2 == 0}

print (even_set(10))

print()
print()

def unique_chars(word):
    return{c for c in word}

print(unique_chars('programming'))