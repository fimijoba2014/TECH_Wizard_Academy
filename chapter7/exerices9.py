import numpy as np


def get_first(arr):
    return arr[0]
print(get_first(np.array([5,6,7])))

print()
print()

def slice_array(arr):
    return arr[1:3]
print(slice_array(np.array([10,20,30,40])))