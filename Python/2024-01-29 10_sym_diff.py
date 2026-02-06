import numpy as np
from sympy import *

x = Symbol('x')

f = 2*x**3-5*x+3*sqrt(x)

print("(a)")
print("f=",f)
fp = f.diff(x)
print("f'=",fp)

f = 1/(2*x**2-5)

print("(b)")
print("f=",f)
fp = f.diff(x)
print("f'=",fp)

f = (4*x**3-5)*E**(2*x)

print("(c)")
print("f=",f)
fp = f.diff(x)
print("f'=",fp)