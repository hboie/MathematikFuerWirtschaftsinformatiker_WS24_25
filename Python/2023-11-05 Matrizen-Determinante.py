import numpy as np

A = np.matrix([[2, -1, 1], [8, -5, 2], [-11, 7, -3]])

print("A:\n", A, "\n")

print("|A|:\n", np.linalg.det(A), "\n")
