import numpy as np

# 1D Array
array_1d = np.array([10, 20, 30, 40, 50])

# 2D Array
array_2d = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

# 3D Array
array_3d = np.array([
    [
        [1, 2],
        [3, 4]
    ],
    [
        [5, 6],
        [7, 8]
    ]
])

print("1D Array:")
print(array_1d)

print("\n2D Array:")
print(array_2d)

print("\n3D Array:")
print(array_3d)

#Output : 
# 1D Array:
# [10 20 30 40 50]

# 2D Array:
# [[1 2 3]
#  [4 5 6]]

# 3D Array:
# [[[1 2]
#   [3 4]]

#  [[5 6]
#   [7 8]]]

# 2. Array Operations

array_a = np.array([10, 20, 30])
array_b = np.array([5, 10, 15])

print("\nArray A:", array_a)
print("Array B:", array_b)

print("\nAddition:")
print(array_a + array_b)

print("\nSubtraction:")
print(array_a - array_b)

print("\nMultiplication:")
print(array_a * array_b)

print("\nDivision:")
print(array_a / array_b)

# Output :
# Array A: [10 20 30]
# Array B: [ 5 10 15]

# Addition:
# [15 30 45]

# Subtraction:
# [ 5 10 15]

# Multiplication:
# [ 50 200 450]

# Division:
# [2. 2. 2.]
# 3. Statistical Operations


data = np.array([10, 20, 30, 40, 50])

print("\nData:", data)

print("\nMean:")
print(np.mean(data))

print("\nMedian:")
print(np.median(data))

print("\nStandard Deviation:")
print(np.std(data))

print("\nMaximum:")
print(np.max(data))

print("\nMinimum:")
print(np.min(data))

print("\nSum:")
print(np.sum(data))

#Output :
#  Data: [10 20 30 40 50]

# Mean:
# 30.0

# Median:
# 30.0

# Standard Deviation:
# 14.142135623730951

# Maximum:
# 50

# Minimum:
# 10

# Sum:
# 150