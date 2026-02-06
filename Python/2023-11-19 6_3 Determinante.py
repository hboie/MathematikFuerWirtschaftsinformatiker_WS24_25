import numpy as np

A = np.matrix([[3, 2], [-2, -5]])
B = np.matrix([[-1, -2, 3], [2, -1, -4], [-1, 3, 5]])
C = np.matrix([[2, -5, 3], [6, -2, -4], [-1, 9, -8]])

print("A:\n", A, "\n")

print("|A|:\n", np.linalg.det(A), "\n")

print("B:\n", B, "\n")

print("|B|:\n", np.linalg.det(B), "\n")

print("C:\n", C, "\n")

print("|C|:\n", np.linalg.det(C), "\n")
