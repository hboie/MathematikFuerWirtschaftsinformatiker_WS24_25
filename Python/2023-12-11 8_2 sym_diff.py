import numpy as np
from sympy import *

x = Symbol("x")

f = 2*x**5-12*x**3+20*x-35

print("(a)")
print("f=",f)
fp = f.diff(x)
print("f'=",fp)
fpp = fp.diff(x)
print("f''=",fpp)

f = 1/(3*x+3)

print("(b)")
print("f=",f)
fp = f.diff(x)
print("f'=",fp)
fpp = fp.diff(x)
print("f''=",fpp)

f = x**3*E**x

print("(c)")
print("f=",f)
fp = f.diff(x)
print("f'=",fp)
fpp = fp.diff(x)
print("f''=",fpp)

f = E**(x**3-5*x+3)

print("(d)")
print("f=",f)
fp = f.diff(x)
print("f'=",fp)
fpp = fp.diff(x)
print("f''=",fpp)

f = log(3*x**2-6)

print("(e)")
print("f=",f)
fp = f.diff(x)
print("f'=",fp)
fpp = fp.diff(x)
print("f''=",fpp)

f = x*sqrt(x-1)

print("(d)")
print("f=",f)
fp = f.diff(x)
print("f'=",fp)
fpp = fp.diff(x)
print("f''=",fpp)
