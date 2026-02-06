import numpy as np

x = np.matrix([[375, 120, 15, 235, 817, 5231]])
y = np.matrix([[250, 40, 10, 200, 600, 200]])
z = np.matrix([[110, 30, 5, 85, 280, 1100]])

print("Bestand:\n", x, "\n")
print("Lieferung:\n", y, "\n")
print("Bestand nach Lieferung:\n", x+y, "\n")

print("Auslieferung:\n", z, "\n")
print("Bestand nach fünf Auslieferungen:\n", x+y-5*z, "\n")
