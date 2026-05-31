import numpy as np

arr = np.array([1,2,3,4,5])
print(arr)
print(type(arr))
print("\n")
#0-D arrays
a = np.array(42)
#print(arr)
#print("\n")
#1-D arrays
b = np.array([1,2,3,4,5])
#print(arr)
#print("\n")
#2-D arrays
c = np.array([[1,2,3],[4,5,6]])
#print(arr)
#print("\n")
#3-D arrays
d = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
#print(arr)

#checking dimensions
print(a.ndim)
print(b.ndim)
print(c.ndim)
print(d.ndim)

z = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
print(z.ndim)
nd5 = np.array([1,2,3,4], ndmin=5)
print(f'number of dimensions : {nd5} ', nd5.ndim)

