import numpy as np

A = np.matrix([[5, 2], [-3, 4]])
B = np.matrix([[1, 4], [-2, 3]])

print("A:\n", A, "\n")
print("B:\n", B, "\n")

print("A*B:\n", np.dot(A,B), "\n")
print("B*A:\n", np.dot(B,A), "\n")
