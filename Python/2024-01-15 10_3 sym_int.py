import numpy as np
from sympy import *

x = Symbol('x')

f = x**2-4

print("(a)")
print("f=",f)
int_f = f.integrate((x,-2,2))
print("Int f=",int_f)

f = abs(x+1)

print("\n(b)")
print("f=",f)
int_f = f.integrate((x,-3,1))
print("Int f=",int_f)

f = 2**x

print("\n(c)")
print("f=",f)
int_f = f.integrate((x,-4,4))
print("Int f=",int_f,"=",int_f.evalf())

f = sqrt(2*x+2)

print("\n(d)")
print("f=",f)
int_f = f.integrate((x,0,2))
print("Int f=",int_f,"=",int_f.evalf())

f = 1/(3*x+1)

print("\n(e)")
print("f=",f)
int_f = f.integrate((x,0,2))
print("Int f=",int_f,"=",int_f.evalf())
