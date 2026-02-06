import numpy as np
from sympy import *

x1, x2 = symbols('x1 x2')

f = -x1**3+5*x1**2-x2**2+3*x2-7

print("(a)")
print("f=",f)
fp1 = f.diff(x1)
print("f1=",fp1)
fp2 = f.diff(x2)
print("f2=",fp2)

fp11 = fp1.diff(x1)
print("f11=",fp11)
fp12 = fp1.diff(x2)
print("f12=",fp12)
fp21 = fp2.diff(x1)
print("f21=",fp21)
fp22 = fp2.diff(x2)
print("f22=",fp22)

f = 5*x1**2*x2+x2**2/x1**3

print("(b)")
print("f=",f)
fp1 = f.diff(x1)
print("f1=",fp1)
fp2 = f.diff(x2)
print("f2=",fp2)

fp11 = fp1.diff(x1)
print("f11=",fp11)
fp12 = fp1.diff(x2)
print("f12=",fp12)
fp21 = fp2.diff(x1)
print("f21=",fp21)
fp22 = fp2.diff(x2)
print("f22=",fp22)

f = log(x1*x2)

print("(c)")
print("f=",f)
fp1 = f.diff(x1)
print("f1=",fp1)
fp2 = f.diff(x2)
print("f2=",fp2)

fp11 = fp1.diff(x1)
print("f11=",fp11)
fp12 = fp1.diff(x2)
print("f12=",fp12)
fp21 = fp2.diff(x1)
print("f21=",fp21)
fp22 = fp2.diff(x2)
print("f22=",fp22)

f = sqrt(x1**2+x2**2)

print("(d)")
print("f=",f)
fp1 = f.diff(x1)
print("f1=",fp1)
fp2 = f.diff(x2)
print("f2=",fp2)

fp11 = fp1.diff(x1)
print("f11=",fp11)
fp12 = fp1.diff(x2)
print("f12=",fp12)
fp21 = fp2.diff(x1)
print("f21=",fp21)
fp22 = fp2.diff(x2)
print("f22=",fp22)
