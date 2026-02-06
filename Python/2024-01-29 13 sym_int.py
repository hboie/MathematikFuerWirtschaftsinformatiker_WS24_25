import numpy as np
from sympy import *

x = Symbol('x')

f = 6*x**2-2*x+4

print("f=",f)
int_f = f.integrate((x, 1, 3))
print("Int f=",int_f)

f = abs(x)

print("f=",f)
int_f = f.integrate((x, -1, 1))
print("Int f=",int_f)