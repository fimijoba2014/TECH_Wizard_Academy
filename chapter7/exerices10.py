import numpy as np


def shallow_copy():
    a = np.array([1,2,3])
    b = a.view()
    b[0] = 99
    return a
print(shallow_copy())