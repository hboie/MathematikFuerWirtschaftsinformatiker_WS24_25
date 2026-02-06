import numpy as np
from sympy import *

x = Symbol("x")

f = (2*x**3+3*x-5)/(x**2-2*x)

print("(a)")
print("f=",f)
fp = f.diff(x)
print("f'=",fp)

f = E**x/sqrt(x**2-2*x+5)

print("(a)")
print("f=",f)
fp = f.diff(x)
print("f'=",fp)

f = log((x**3-2)/sqrt(x))

print("(a)")
print("f=",f)
fp = f.diff(x)
print("f'=",fp)

