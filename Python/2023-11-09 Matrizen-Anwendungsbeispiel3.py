import numpy as np

x = np.array([8, 10])
A = np.matrix([[50, 10, 40], [10, 0, 10], [0, 20, 0], [0, 100, 50]])
B = np.matrix([[2, 0], [1, 2], [1, 2]])

print("x:\n", x, "\n")
print("A:\n", A, "\n")
print("B:\n", B, "\n")

y = np.squeeze(np.asarray(np.dot(B,x)))
print("y=A*x:\n", y, "\n")

z = np.squeeze(np.asarray(np.dot(A,y)))
print("z=B*y:\n", z, "\n")

C = np.dot(A,B)
print("C=A*B:\n", C, "\n")

z = np.dot(C,x)
print("z=C*x:\n", z, "\n")