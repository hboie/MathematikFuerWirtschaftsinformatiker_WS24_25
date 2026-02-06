import numpy as np
from sympy import *

x1, x2, x3 = symbols('x1 x2 x3')

f = x1**2*x2**2-2*x2**2*x3**2-5*x1*x2*x3+5*x2*x3+12

print("(a)")
print("f=",f)
fp1 = f.diff(x1)
print("f1=",fp1)
fp2 = f.diff(x2)
print("f2=",fp2)
fp3 = f.diff(x3)
print("f3=",fp3)

f = E**x1*E**(-x2)*E**x3

print("(b)")
print("f=",f)
fp1 = f.diff(x1)
print("f1=",fp1)
fp2 = f.diff(x2)
print("f2=",fp2)
fp3 = f.diff(x3)
print("f3=",fp3)

f = x1*(E**(x2)+x3**2)

print("(c)")
print("f=",f)
fp1 = f.diff(x1)
print("f1=",fp1)
fp2 = f.diff(x2)
print("f2=",fp2)
fp3 = f.diff(x3)
print("f3=",fp3)

