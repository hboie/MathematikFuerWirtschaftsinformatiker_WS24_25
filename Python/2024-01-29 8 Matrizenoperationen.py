import numpy as np

A = np.matrix([[-1, 3, 5], [-1, -2, 4]])
B = np.matrix([[-3, 2], [-2, -3], [2, 1]])

print("A:\n", A, "\n")
print("B:\n", B, "\n")

print("A*B:\n", np.dot(A,B), "\n")
print("A+B^T:\n", A+B.getT(), "\n")
