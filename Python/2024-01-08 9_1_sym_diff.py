import numpy as np
from sympy import *

x1, x2 = symbols('x1 x2')

f = 2*x1**2-3*x2**2-5*x1+6*x2-35

print("(a)")
print("f=",f)
fp1 = f.diff(x1)
print("f1=",fp1)
fp2 = f.diff(x2)
print("f2=",fp2)

f = x1**3-5*x2**2-6*x1**2*x2+3*x1*x2**2-7*x1*x2-123

print("(b)")
print("f=",f)
fp1 = f.diff(x1)
print("f1=",fp1)
fp2 = f.diff(x2)
print("f2=",fp2)

f = (x1**2-2*x1+5)*(2*x2**2-x2+3)

print("(c)")
print("f=",f)
fp1 = f.diff(x1)
print("f1=",fp1)
fp2 = f.diff(x2)
print("f2=",fp2)

f = (x1+x2)*E**x2

print("(d)")
print("f=",f)
fp1 = f.diff(x1)
print("f1=",fp1)
fp2 = f.diff(x2)
print("f2=",fp2)

f = x1*E**(x1+x2)

print("(e)")
print("f=",f)
fp1 = f.diff(x1)
print("f1=",fp1)
fp2 = f.diff(x2)
print("f2=",fp2)

f = 1/(2*pi)*E**(-(x1**2+x2**2)/2)

print("(f)")
print("f=",f)
fp1 = f.diff(x1)
print("f1=",fp1)
fp2 = f.diff(x2)
print("f2=",fp2)

f = E**x1*(x2**3-5*x2**2-7)

print("(g)")
print("f=",f)
fp1 = f.diff(x1)
print("f1=",fp1)
fp2 = f.diff(x2)
print("f2=",fp2)

f = log(x1**2+x2**2)

print("(h)")
print("f=",f)
fp1 = f.diff(x1)
print("f1=",fp1)
fp2 = f.diff(x2)
print("f2=",fp2)

f = (x1+x2)/(x1**2+x2**2+2)

print("(i)")
print("f=",f)
fp1 = f.diff(x1)
print("f1=",fp1)
fp2 = f.diff(x2)
print("f2=",fp2)
