import numpy as np
from sympy import *

x = Symbol('x')

f = (2*x+1)*E**(2*x)

print("(a)")
print("f=",f)
int_f = f.integrate(x)
print("Int f=",int_f)

f = x**5*log(x)

print("\n(b)")
print("f=",f)
int_f = f.integrate(x)
print("Int f=",int_f)

f = E**x*sin(x)

print("\n(c)")
print("f=",f)
int_f = f.integrate(x)
print("Int f=",int_f)

f = log(x)/x

print("\n(d)")
print("f=",f)
int_f = f.integrate(x)
print("Int f=",int_f)
