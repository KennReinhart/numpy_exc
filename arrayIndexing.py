import numpy as np

arr = np.array([1,2,3,4])
print(arr[1])
print(arr[2])
print(arr[3])
print(arr[1] + arr[2] + arr[3])
print(arr[1], arr[2], arr[3])

arr2d = np.array([[1,2,3],[4,5,6]])
print(arr2d)
print(arr2d[::-1, ::-1])
# print(f'{arr2d.ndim} dimensions : {arr2d.ndim}')
# print(f'{arr2d.shape} dimensions : {arr2d.shape}')
print(f'1st element on 1st row is {arr2d[0, 0]}, second on 2nd row is {arr2d[0, 1]}')

arr3d = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
print(arr3d)
print(arr3d[0, 1, 2])
print(arr3d[1, 1, 2]) #3rd element 2nd dimension on 1st array
print(arr3d[1, 1, -1]) #last indexing

arr = np.array([10, 15, 20, 25, 30, 35, 40])
print(arr[1:4:2])