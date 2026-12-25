import numpy as np

# arr = np.array([10, 20, 30, 40, 50, 60])
            #    0,  1,  2,  3,  4,  5 

# print(arr[0])
# print(arr[1])
# print(arr[2])
# print(arr[3])
# print(arr[4])
# print(arr[5])
# print(arr[6])

# print(arr[-3])

# array[start : stop : step]

# arr = np.array([10, 20, 30, 40, 50, 60])
            #    0,  1,  2,  3,  4,  5 
# print(arr[1:4])
# print(arr[:3])
# print(arr[3:])
# print(arr[:])
# print(arr[::2])
# print(arr[1::2])

# print(arr[5:2])
# print(arr[5:2:-1])



# 

# arr = np.array([
#     [10, 20,  30,  40],
#     [50, 60,  70,  80],
#     [90, 100, 110, 120]
# ])

# array[row, column]
# print(arr[2, 0])
# print(arr[0, 0])    # 10
# print(arr[1, 2])    # 70
# print(arr[2, 3])    # 120
# print(arr[-1, -1])  # 120

# print(arr[0])
# print(arr[:, 2])

# Two Dimensional Slicing
# arr[row, column]
# arr[row_start:row_stop, col_start:col_stop]
arr = np.array([
    [10, 20,  30,  40],
    [50, 60,  70,  80],
    [90, 100, 110, 120]
])
# print(arr[0:2, :])
# print(arr[:, 0:2])
# print(arr[1: ,1:3])
"""
| Expression | Purpose |
|---|---|
| arr[0, :] | First row |
| arr[:, 0] | First column |
| arr[-1, :] | Last row |
| arr[:, -1] | Last column |
| arr[::2, :] | Alternate rows |
| arr[:, ::2] | Alternate columns |
| arr[::-1, :] | Reverse row order |
| arr[:, ::-1] | Reverse column order |
| arr[::-1, ::-1] | Reverse both axes |

"""