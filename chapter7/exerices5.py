import numpy as np

def list_square():
    return [x*x for x in range(1000)]
print(list_square())

print()
print()

def numpy_square():
    arr = np.arange(1000)
    return arr*arr
print(numpy_square())