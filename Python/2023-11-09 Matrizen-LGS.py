import numpy as np

x = np.array([6, 16, 19])
A = np.matrix([[1, 1, 2], [2, -2, -4], [3, -1, 1]])
Ainv = np.matrix([[1/2, 1/4, 0], [7/6, 5/12, -2/3], [-1/3, -1/3, 1/3]])

print("x:\n", x, "\n")
print("A:\n", A, "\n")

print("|A|:\n", np.linalg.det(A), "\n")

print("A^-1:\n", Ainv, "\n")

print("A^-1*x:\n", np.dot(Ainv,x), "\n")
