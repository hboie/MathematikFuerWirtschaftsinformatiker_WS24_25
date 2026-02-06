import numpy as np

A = np.matrix([[1, -2, 5], [3, 1, 0]])
C = np.matrix([[2, 0, -1], [3, -2, 5], [1, -2, 0]])

print("A:\n", A, "\n")
print("C:\n", C, "\n")

print("A*C:\n", np.dot(A,C), "\n")
