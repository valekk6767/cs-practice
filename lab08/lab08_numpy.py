import numpy as np

hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("hours =", hours)
print("hours.shape =", hours.shape)
print("hours.ndim  =", hours.ndim)
print("hours.size  =", hours.size)
print("hours.dtype =", hours.dtype)
print("line =", line)
print("zeros =", zeros)
print("unknown_table =\n", unknown_table)
print("identity =\n", identity)

print(hours[2])
print(hours[-1])
print(hours[2:6])
print(hours[::2])
print(hours[::-1])

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print(temperatures.shape)
print(temperatures.ndim)
print(temperatures.size)
print(temperatures[1, 2])
print(temperatures[0])
print(temperatures[:, -1])
print(temperatures[:2, 1:])
print(temperatures[:2, 1:3])

matrix = np.arange(1, 26).reshape(5, 5)

first_three = matrix[:3]
last_two = matrix[-2:]
first_two_cols = matrix[:, :2]
block = matrix[1:4, 2:5]
corner = matrix[-2:, -2:]

print(first_three)
print(first_three.shape)
print(last_two)
print(last_two.shape)
print(first_two_cols)
print(first_two_cols.shape)
print(block)
print(block.shape)
print(corner)
print(corner.shape)

vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9

print(vector)
print(small_matrix)

changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[1::2] = -1

print(changed_hours)
print(hours)

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100

print(changed_matrix)
print(matrix)

numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T

print(numbers.shape)
print(table.shape)
print(transposed.shape)