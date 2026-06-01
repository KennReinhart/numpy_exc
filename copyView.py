'''
 Copy, is a new array
 View, is just a view of the original array
'''

import numpy as np

arr = np.array([1,2,3,4,5])
x = arr.copy()
arr[0] = 42
print(arr)
print(x)

y = arr.view()
print(y)
y[0] = 40

print(arr)
print(y)
