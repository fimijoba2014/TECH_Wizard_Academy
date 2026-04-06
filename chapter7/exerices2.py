from numpy import matrix
import numpy as np


def array_info(arr):
    return arr.shape,arr.ndim
print(array_info(matrix))

print()
print()

def array_details(arr):
    return arr.dtype,arr.size
print(array_details(numbers))