import numpy as np
from sympy import *

x = Symbol('x')

f = 3*x**2-x+5

print("(a)")
print("f=",f)
int_f = f.integrate(x)
print("Int f=",int_f)

f = E**(2*x)

print("\n(b)")
print("f=",f)
int_f = f.integrate(x)
print("Int f=",int_f)

f = 2**x

print("\n(c)")
print("f=",f)
int_f = f.integrate(x)
print("Int f=",int_f)

f = x**3+3**x

print("\n(d)")
print("f=",f)
int_f = f.integrate(x)
print("Int f=",int_f)

f = 2*x**2+1/x

print("\n(e)")
print("f=",f)
int_f = f.integrate(x)
print("Int f=",int_f)
