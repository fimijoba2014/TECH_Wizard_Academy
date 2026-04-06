import numpy as np


def deep_copy():
    a=np.array([1,2,3])
    b=a.copy()
    b[0]=100
    return a

print(deep_copy())
