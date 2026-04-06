import numpy as np


def calculate_stats(arr):
    return arr.mean(),arr.sum()
print(calculate_stats(np.array([10,20,30])))

print()
print()

def min_max(arr):
    return arr.min(),arr.max()
print(min_max(np.array([3,7,2,9])))