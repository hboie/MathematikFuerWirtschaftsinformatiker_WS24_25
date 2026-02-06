import numpy as np
from sympy import *

x = Symbol('x')

f = 6*x**2*log(x)

print("f=",f)
int_f = f.integrate(x)
print("Int f=",int_f)

f = abs(x-2)

print("f=",f)
int_f = f.integrate((x, 0, 4))
print("Int f=",int_f)

f = 1/sqrt(2*pi)*E**(-x**2/2)

print("f=",f)
int_f = f.integrate((x, -oo, oo))
print("Int f=",int_f)
