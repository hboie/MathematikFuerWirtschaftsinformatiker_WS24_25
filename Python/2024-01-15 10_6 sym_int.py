import numpy as np
from sympy import *

x = Symbol('x')

f = 2/x**3

print("(a)")
print("f=",f)
int_f = f.integrate((x,1,oo))
print("Int f=",int_f)

f = 1/(2*sqrt(x-3))

print("\n(b)")
print("f=",f)
int_f = f.integrate((x,2,28))
print("Int f=",int_f)

f = x/(x**2+1)**2

print("\n(c)")
print("f=",f)
int_f = f.integrate((x,0,oo))
print("Int f=",int_f)

f = x**2*E**(-x**3)

print("\n(d)")
print("f=",f)
int_f = f.integrate((x,0,oo))
print("Int f=",int_f)
