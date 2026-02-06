import numpy as np

A = np.matrix([[2, -3, -1], [-2, 5, 3]])
B = np.matrix([[6, -2], [2, -1], [-3, 2]])
C = np.matrix([[2, -3], [-1, 2]])

print("A:\n", A, "\n")
print("B:\n", B, "\n")
print("C:\n", C, "\n")

print("A*B:\n", np.dot(A,B), "\n")
print("B*A:\n", np.dot(B,A), "\n")
print("C*A:\n", np.dot(C,A), "\n")
print("C^T*B^T:\n", np.dot(C.getT(),B.getT()), "\n")
print("B*C*A:\n", np.dot(np.dot(B,C),A), "\n")
print("B*A^T:\n", B+A.getT(), "\n")
print("B*A^T:\n", np.dot(C,A)+np.dot(B,C).getT(), "\n")
