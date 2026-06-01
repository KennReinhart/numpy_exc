import numpy as np
'''
[start:end:step].
    kalau tidak ada start di anggap 0 atau yang ada,
    kalau tidak ada end di anggap keseluruhan dimulai dari start
    kalau tidak ada step dianggap 1
    kalau reverse (-1) otomatis dengan step (-2) reverse step 2 dst
'''
#1 dimensi
arr = np.array([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15])
print(arr[:])
print(arr[1:])
print(arr[2:10])
print(arr[10:])
print(arr[::2])
print(arr[::-1]) #reverse indexing step 1
print(arr[::-2]) #reverse indexing step 2
print(arr[13:3:-2]) #reverse indexing step 2 using start and end
print(arr[::-4])

#2 dimensi
arr2d = np.array([[1,2,3],[4,5,6]])
print(arr2d[1])
print(np.flip(arr2d)) #reverse all the arraylist accross dimension
print(arr2d[:, :2])

#3 dimensi
arr3d = np.array([[[1,2,3],[4,5,6]], [[7,8,9],[10,11,12]]])
print(np.flip(arr3d))
print(arr3d[1, 0])