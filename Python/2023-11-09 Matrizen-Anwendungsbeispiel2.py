import numpy as np

x = np.array([40, 35, 25])
A = np.matrix([[0.7, 0.05, 0.1], [0.2, 0.9, 0.1], [0.1, 0.05, 0.8]])

print("x:\n", x, "\n")
print("A:\n", A, "\n")

print("A*x:\n", np.dot(A,x), "\n")
