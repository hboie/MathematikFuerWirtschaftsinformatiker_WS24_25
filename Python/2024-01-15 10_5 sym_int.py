import numpy as np
from sympy import *

x = Symbol('x')

f = 2*x/(x**2+4)

print("(a)")
print("f=",f)
int_f = f.integrate(x)
print("Int f=",int_f)

f = x**2/(1-5*x**3)

print("\n(b)")
print("f=",f)
int_f = f.integrate(x)
print("Int f=",int_f)

f = E**sqrt(x)/(2*sqrt(x))

print("\n(c)")
print("f=",f)
int_f = f.integrate(x)
print("Int f=",int_f)

f = E**x/(1-E**x)

print("\n(d)")
print("f=",f)
int_f = f.integrate(x)
print("Int f=",int_f)

f = x*sin(x**2)

print("\n(e)")
print("f=",f)
int_f = f.integrate(x)
print("Int f=",int_f)