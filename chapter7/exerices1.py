import numpy as np

def create_array_from_list(data_list):
    return np.array(data_list)
numbers=create_array_from_list([10,20,30,40])
print(numbers)

print()
print()

def create_2d_array():
    return np.array([[1,2,3],[4,5,6]])

matrix=create_2d_array()
print(matrix)