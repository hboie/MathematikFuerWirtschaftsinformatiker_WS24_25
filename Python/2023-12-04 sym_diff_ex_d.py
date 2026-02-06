import numpy as np
from sympy import *

x = Symbol("x")
y = (2*x**3-3*x)/(x**2-x)

yprime = y.diff(x)

print(yprime)