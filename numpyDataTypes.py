import numpy as np
'''
    strings - used to represent text data given quote marks e.g "ABCD",
    integer - used to represent integer data e.g 1, -1,
    float - used to represent float data e.g 1.2, 42.42,
    complex - used to represent complex data e.g 1.0 + 2.0j, 1.5 + 2.5j,
    ndarray - used to represent ndarray data,
    boolean - used to represent True or False
'''

'''
    Data Types
    i - integer
    b - boolean
    u - unsigned integer
    d - decimal
    f - float
    c - complex
    m - timedelta
    M - datetime
    O - object
    S - string
    U - unicode string
    V - fixed chunk of memory for other type (void)
'''

import numpy as np
arr = np.array(['apple', 'banana', 'cherry', 'delapannn'])
print(arr.dtype)
#<U6 u for unsigned integer 9 for size, the biggest one is delapannn

arrN = np.array([1.1, 2.1, 3.1])
newArrN = arrN.astype(int)
print(newArrN)
print(newArrN.dtype)
arrBool = np.array([1, 0, 1, 0, 2, 4])
newArrBool = arrBool.astype(bool)
print(newArrBool)
print(newArrBool.dtype)