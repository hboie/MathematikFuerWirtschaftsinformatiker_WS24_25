import numpy as np

C = np.matrix([[-1, 3/2], [2, -2,]])

print("C:\n", C, "\n")

print("|C|:\n", np.linalg.det(C), "\n")
print("C-1:\n", C.getI(), "\n")
