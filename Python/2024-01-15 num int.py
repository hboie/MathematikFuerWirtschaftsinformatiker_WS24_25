import numpy as np
from scipy import *

def f(xP):
    return abs(xP-2)

def gaussian(xP):
    return 1/np.sqrt(2*np.pi)*np.exp(-xP**2/2)

res = integrate.quad(f, 0, 4)
print("Int |x-2| von 0 bis 4:", res)

res = integrate.quad(gaussian, -5, 5)
print("Int Gauss-Funktion von -5 bis 5:", res)

res = integrate.quad(gaussian, -np.inf, np.inf)
print("Int Gauss-Funktion von -unendlich bis unendlich:", res)

print("Ergebnis:", res[0])

