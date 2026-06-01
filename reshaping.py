'''
 Reshaping means changing the shape of an array
 The shape of an array is the number of elements in each dimension
'''

import numpy as np

arr = np.array([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16])
newarr = arr.reshape(-1,1)
arr2D = arr.reshape(2,8)
# print(newarr)
print(arr2D)